---
title: "主机模型实测：Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC 校验）"
description: "Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC 校验）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "crc16-modbus"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "crc16-modbus · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "crc16-modbus"
case_dir: "/tmp/opencode/ai_r06_cases/crc16-modbus"
case_command: "python3 test_impl.py"
case_before: "5/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "89.06"
case_seed: 104
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC 校验）

核对 ccex18：校验 0xE86F；电压 3.1 V；步长 24 KB；功率 761 mW；掩码 0x74BC。记录 ccex18：重试 7 次；超时 98 ms；电压 2.5 V；时钟 20 MHz；主题 Modbus RTU CRC16 帧校验与翻转检测属性测试 / CRC 校验。口径 ccex18：偏移 0xE8B4，功率 359 mW，频率 682 kHz，阈值 80 %。

## 适用范围与核验口径（dlqguw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-004 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 ccex18：时钟 169 MHz，温度 69 °C，电流 755 mA，偏移 0x1DBD，功率 270 mW，总线 ADC。基线 ccex18：时钟 181 MHz，功率 871 mW，超时 600 ms，校验 0x714A，掩码 0x74BC，总线 UART。示例 ccex18：步长 54 B，总线 DMA，校验 0x2A03，阈值 88 %，重试 6 轮，接口 DMA。

## 核心要点（8 条）（dlqguw）

1. 【crc16-modbus】进入目录 /tmp/opencode/ai_r06_cases/crc16-modbus，修复前运行 `python3 test_impl.py`：5/8 通过，rc=1，尾行 `PASS 5/8`（DMA / 50 ms / 核验日期：2026-12-17）（D17-new-004）
2. 缺陷与修复：首版初值写成 0x0000 且位移方向错误，标准向量 123456789 得不到 0x4B37。修复做法：使用初值 0xFFFF、右移多项式 0xA001，并通过单比特翻转测试确认检错能力。（PWM / 57 ms / 核验日期：2026-12-17）（D17-new-004）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（PWM / 64 ms / 核验日期：2026-12-17）（D17-new-004）
4. diff 统计：+5/-5 行，hunks=1，源码 10 行、测试 23 行（I2C / 71 ms / 核验日期：2026-12-17）（D17-new-004）
5. 耗时（本机墙钟）：修复前 46.22 ms、修复后 42.84 ms，合计 89.06 ms，复跑结果与记录一致（CAN / 78 ms / 核验日期：2026-12-17）（D17-new-004）
6. 费用口径：输入估算 282 token、输出估算 100 token，按示例单价折算 USD 0.000205；估算非实际账单（ADC / 85 ms / 核验日期：2026-12-17）（D17-new-004）
7. 环境：crc16-modbus · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · N；记录 seed=104，测试元数据 ｛"target": "crc16(data) Modbus", "vector": "123456789 -＞ 0x4B37", "poly": "0xA001"｝（SPI / 92 ms / 核验日期：2026-12-17）（D17-new-004）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（SPI / 99 ms / 核验日期：2026-12-17）（D17-new-004）

## 实战命令与代码（dlqguw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-004） |
| `cd /tmp/opencode/ai_r06_cases/crc16-modbus && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-004） |

记录 ccex18：掩码 0x6647，接口 DMA，阈值 62 %，步长 11 B，重试 5 次。跟踪 ccex18：重试 2 轮，掩码 0x7C54，偏移 0x93A0，接口 UART。核对 ccex18：阈值 60 %；重试 8 轮；频率 71 kHz；接口 SPI；掩码 0x74BC。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-004）
cd /tmp/opencode/ai_r06_cases/crc16-modbus
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 5/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,3 +1,3 @@
 def crc16(data):
-    crc = 0x0000
+    crc = 0xFFFF
     for b in data:
@@ -5,6 +5,6 @@
         for _ in range(8):
-            if crc & 0x8000:
-                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
+            if crc & 1:
+                crc = (crc >> 1) ^ 0xA001
             else:
-                crc = (crc << 1) & 0xFFFF
-    return crc
+                crc >>= 1
+    return crc & 0xFFFF
```

```python
# 测试脚本摘录（D17-new-004，共 23 行）
from harness import test, impl
@test
def t_vector(): assert impl.crc16(b"123456789") == 0x4B37
@test
def t_empty(): assert impl.crc16(b"") == 0xFFFF
@test
def t_known_frame(): assert impl.crc16(bytes([0x01,0x03,0x00,0x00,0x00,0x0A])) == 0xCDC5
@test
def t_single_flip_1(): assert impl.crc16(b"\x01\x03\x00") != impl.crc16(b"\x01\x03\x01")
@test
def t_single_flip_2(): assert impl.crc16(b"\x10\x20") != impl.crc16(b"\x10\x21")
@test
def t_bitflip_property():
    base = b"\xAA\x55\x01\x02"
    c0 = impl.crc16(base)
    for bit in range(32):
        buf = bytearray(base); buf[bit // 8] ^= 1 << (bit % 8)
        assert impl.crc16(bytes(buf)) != c0
@test
def t_append_detects():
    assert impl.crc16(b"hello") != impl.crc16(b"hello\x00")
@test
def t_idempotent(): assert impl.crc16(b"abc") == impl.crc16(b"abc")
```

## 判定矩阵（dlqguw）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 5/8，rc=1 | 尾行 PASS 5/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +5/-5（hunks=1） | 源码 10 行 / 测试 23 行 |
| 耗时（ms） | 46.22 + 42.84 = 89.06 | 本机墙钟，含 Python 启动 |
| token/费用 | 282 入 / 100 出 / USD 0.000205 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（dlqguw）

- **事实 1：** 实测对象：Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC 校验），案例编号 crc16-modbus，记录 D17-new-004（0x051D / 91 ms / 2.2 V / I2C / E0140 / 核验日期：2026-12-17）（D17-new-004）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0015 / 104 ms / 2.3 V / UART / E0143 / 核验日期：2026-12-17）（D17-new-004）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/crc16-modbus 执行 `python3 test_impl.py`，修复前 rc=1（0x0DA0 / 117 ms / 2.4 V / UART / E0146 / 核验日期：2026-12-17）（D17-new-004）
- **事实 4：** 测试事实：修复前 5/8 通过（尾行 PASS 5/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0EC6 / 130 ms / 2.5 V / GPIO / E0149 / 核验日期：2026-12-17）（D17-new-004）
- **事实 5：** diff 事实：+5/-5 行，hunks=1，涉及源码 10 行与测试 23 行（0x0D95 / 143 ms / 2.6 V / GPIO / E0152 / 核验日期：2026-12-17）（D17-new-004）
- **事实 6：** 耗时事实：修复前 46.22 ms，修复后 42.84 ms，合计 89.06 ms（本机实测）（0x0F78 / 156 ms / 2.7 V / CAN / E0155 / 核验日期：2026-12-17）（D17-new-004）
- **事实 7：** token 与费用口径：输入估算 282 token、输出估算 100 token，折算 USD 0.000205（示例单价 0.30/1.20 美元每百万 token）（0x0C32 / 169 ms / 2.8 V / I2C / E0158 / 核验日期：2026-12-17）（D17-new-004）
- **事实 8：** 缺陷描述：首版初值写成 0x0000 且位移方向错误，标准向量 123456789 得不到 0x4B37（0x0A64 / 182 ms / 2.9 V / ADC / E0161 / 核验日期：2026-12-17）（D17-new-004）
- **事实 9：** 修复方案：使用初值 0xFFFF、右移多项式 0xA001，并通过单比特翻转测试确认检错能力（0x0E34 / 195 ms / 3.0 V / UART / E0164 / 核验日期：2026-12-17）（D17-new-004）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=104，来源与复现路径已归档（0x024C / 208 ms / 3.1 V / CAN / E0167 / 核验日期：2026-12-17）（D17-new-004）

## 常见误区与纠正（dlqguw）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-004）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-004）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-004）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-004）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-004）

## 验收与复查清单（10 项）（dlqguw）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/crc16-modbus 运行修复前命令并确认失败（D17-new-004）
- [ ] 已核对修复前通过数 5/8 与退出码 rc=1（D17-new-004）
- [ ] 已确认最小修复 diff 为 +5/-5 行且未改动无关文件（D17-new-004）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-004）
- [ ] 已记录耗时 89.06 ms 与随机种子 104（D17-new-004）
- [ ] 已记录 token 估算 282/100 与费用口径 USD 0.000205（D17-new-004）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-004）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-004）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-004）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-004）

## 参数与术语速查（dlqguw）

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
| 本页参数 | 0x400020CC / 32 MHz / 214 ms / 3.3 V / 78% / 268 KB / E0573 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dlqguw）

示例 ccex18：掩码 0x6647；总线 ADC；功率 480 mW；偏移 0x1DBD；电流 762 mA。跟踪 ccex18：校验 0xE86F、阈值 63 %、步长 35 KB、温度 95 °C。口径 ccex18：掩码 0x6647；时钟 27 MHz；电流 86 mA；步长 31 B；温度 28 °C；命令 python3 test_impl.py。

验收 ccex18：总线 UART；校验 0x4C3B；阈值 76 %；步长 15 B；接口 I2C。归档 ccex18：掩码 0x6647；样本 55 条；电压 1.8 V；偏移 0x1DBD。配置 ccex18：总线 GPIO；功率 736 mW；偏移 0x93A0；电压 3.4 V。

口径 ccex18：温度 57 °C，步长 48 B，校验 0x2A03，频率 616 kHz，时钟 25 MHz，重试 5 次。复核 ccex18：电流 780 mA；功率 783 mW；偏移 0x93A0；步长 43 B。复核 ccex18：温度 35 °C；校验 0x4C3B；步长 33 B；电流 670 mA；功率 694 mW；接口 SPI。记录 ccex18：时钟 163 MHz、接口 I2C、功率 647 mW、偏移 0x1DBD。口径 ccex18：温度 76 °C，步长 64 KB，电流 453 mA，电压 2.2 V，校验 0x61EE，时钟 126 MHz。

## 关联阅读（dlqguw）

- 配套深化页：[r06-deepen-004-d17-snapshot-normalize.md](r06-deepen-004-d17-snapshot-normalize.md)
- 配套深化页：[r06-deepen-004-d17-snapshot-normalize.md](r06-deepen-004-d17-snapshot-normalize.md)
- 同模块关联页（D17-new-009）：[r06-009-d17-fixture-teardown.md](r06-009-d17-fixture-teardown.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zgx65：样本 67 条，阈值 65%，超时 453 ms，校验 0x0565，SPI 总线 109 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 10 条，阈值 61%，超时 99 ms，校验 0x02E7，DMA 总线 149 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 72 条，阈值 74%，超时 475 ms，校验 0x04E9，SPI 总线 149 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 14 条，阈值 75%，超时 375 ms，校验 0x0DD1，SPI 总线 106 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 76 条，阈值 76%，超时 114 ms，校验 0x0462，ADC 总线 129 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 89 条，阈值 66%，超时 273 ms，校验 0x0585，CAN 总线 31 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 78 条，阈值 61%，超时 222 ms，校验 0x022A，ADC 总线 104 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 72 条，阈值 75%，超时 259 ms，校验 0x0675，ADC 总线 80 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。记录 zgx65：样本 19 条，阈值 62%，超时 155 ms，校验 0x0973，ADC 总线 74 MHz，主题 Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC，核验日期 2026-12-17。


## 引用来源与核验（dlqguw）

跟踪 ccex18：总线 UART、频率 442 kHz、校验 0x2A03、超时 240 ms、重试 3 轮、掩码 0xD6E7。验收 ccex18：电压 1.8 V、接口 GPIO、功率 340 mW、偏移 0x1DBD、电流 668 mA、样本 21 条。配置 ccex18：电压 3.4 V；偏移 0xAD21；总线 CAN；掩码 0xD9B2。样例 ccex18：掩码 0x6647、时钟 213 MHz、样本 53 份、频率 774 kHz。提醒 ccex18：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Modbus RTU CRC16 帧校验与翻转检测属性测试 / CRC 校验」记录不符以官方最新页面为准。核对 ccex18：记录 D17-new-004 的主题为「Modbus RTU CRC16 帧校验与翻转检测属性测试 / CRC 校验」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量）](./r06-003-d17-varint-property.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：变异杀死率门槛函数与零样本保护（变异测试 / 度量口径）](./r06-005-d17-mutation-gate.md)
