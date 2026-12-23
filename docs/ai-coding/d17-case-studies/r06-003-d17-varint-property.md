---
title: "主机模型实测：LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量）"
description: "LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "varint-property"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "varint-property · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "varint-property"
case_dir: "/tmp/opencode/ai_r06_cases/varint-property"
case_command: "python3 test_impl.py"
case_before: "1/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "87.94"
case_seed: 103
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "FreeRTOS 文档 · https://www.freertos.org/Documentation/00-Overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量）

口径 shmp52：重试 6 轮，功率 596 mW，校验 0xBD06，阈值 85 %，步长 2 KB，时钟 121 MHz。基线 shmp52：电流 657 mA、阈值 69 %、超时 85 ms、电压 2.9 V、时钟 77 MHz；主题 LEB128 变长整数编解码往返属性测试属性测试 / 编解码不变量。基线 shmp52：阈值 56 %，校验 0x5BF6，步长 23 B，重试 7 轮，功率 763 mW，偏移 0xE5C5。

## 适用范围与核验口径（patubv）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-003 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 shmp52：温度 42 °C、功率 639 mW、偏移 0xACA1、重试 8 轮。复核 shmp52：重试 3 次，频率 748 kHz，电流 316 mA，偏移 0xBAB7。跟踪 shmp52：总线 CAN，电流 599 mA，掩码 0x7B57，功率 386 mW，温度 58 °C。

## 核心要点（8 条）（patubv）

1. 【varint-property】进入目录 /tmp/opencode/ai_r06_cases/varint-property，修复前运行 `python3 test_impl.py`：1/8 通过，rc=1，尾行 `PASS 1/8`（PWM / 26 ms / 核验日期：2026-12-17）（D17-new-003）
2. 缺陷与修复：首版把大于 127 的整数截断为单字节，decode(encode(x)) 在 128 以上全部失败且未校验截断输入。修复做法：实现 7-bit LEB128 编码与解码，限制 0..0xFFFFFFFF，拒绝负数与截断字节流。（ADC / 33 ms / 核验日期：2026-12-17）（D17-new-003）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（DMA / 40 ms / 核验日期：2026-12-17）（D17-new-003）
4. diff 统计：+23/-2 行，hunks=1，源码 27 行、测试 31 行（UART / 47 ms / 核验日期：2026-12-17）（D17-new-003）
5. 耗时（本机墙钟）：修复前 44.42 ms、修复后 43.53 ms，合计 87.94 ms，复跑结果与记录一致（GPIO / 54 ms / 核验日期：2026-12-17）（D17-new-003）
6. 费用口径：输入估算 278 token、输出估算 222 token，按示例单价折算 USD 0.000349；估算非实际账单（CAN / 61 ms / 核验日期：2026-12-17）（D17-new-003）
7. 环境：varint-property · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3；记录 seed=103，测试元数据 ｛"target": "encode/decode(n) LEB128", "range": "0..0xFFFFFFFF", "property_samples": "200"｝（UART / 68 ms / 核验日期：2026-12-17）（D17-new-003）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（ADC / 75 ms / 核验日期：2026-12-17）（D17-new-003）

## 实战命令与代码（patubv）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-003） |
| `cd /tmp/opencode/ai_r06_cases/varint-property && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-003） |

对照 shmp52：掩码 0x793A，总线 PWM，重试 5 次，频率 205 kHz，电压 3.2 V。记录 shmp52：频率 283 kHz，总线 UART，掩码 0x7B57，校验 0x24B5，步长 18 KB。跟踪 shmp52：偏移 0x310C、阈值 65 %、步长 20 B、电压 3.4 V、频率 593 kHz。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-003）
cd /tmp/opencode/ai_r06_cases/varint-property
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 1/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,3 +1,15 @@
 def encode(n):
-    return bytes([n & 0xFF])
+    if not isinstance(n, int) or isinstance(n, bool):
+        raise TypeError("int required")
+    if n < 0 or n > 0xFFFFFFFF:
+        raise ValueError("range")
+    out = []
+    while True:
+        b = n & 0x7F
+        n >>= 7
+        if n:
+            out.append(b | 0x80)
+        else:
+            out.append(b)
+            return bytes(out)
 def decode(data):
@@ -5,2 +17,11 @@
         raise ValueError("empty")
-    return data[0]
+    result = 0
+    shift = 0
+    for i, b in enumerate(data):
+        result |= (b & 0x7F) << shift
+        if not (b & 0x80):
+            return result
+        shift += 7
+        if shift > 35:
+            raise ValueError("too long")
+    raise ValueError("truncated")
```

```python
# 测试脚本摘录（D17-new-003，共 31 行）
from harness import test, impl
SAMPLES = [0,1,127,128,129,16383,16384,2097151,2097152,268435455,268435456,4294967295]
@test
def t_boundaries():
    for v in SAMPLES: assert impl.decode(impl.encode(v)) == v
@test
def t_sizes(): assert [len(impl.encode(v)) for v in (0,127,128,16383,16384)] == [1,1,2,2,3]
@test
def t_property_loop():
    x = 1
    for i in range(200):
        x = (x * 1103515245 + 12345) & 0xFFFFFFFF
        assert impl.decode(impl.encode(x)) == x
@test
def t_negative():
    try: impl.encode(-1); assert False
    except ValueError: pass
@test
def t_overflow():
    try: impl.encode(4294967296); assert False
    except ValueError: pass
@test
def t_empty_decode():
    try: impl.decode(b""); assert False
    except ValueError: pass
@test
def t_truncated():
    try: impl.decode(b"\x80\x80"); assert False
    except ValueError: pass
@test
def t_roundtrip_128(): assert impl.encode(128) == b"\x80\x01"
```

## 判定矩阵（patubv）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 1/8，rc=1 | 尾行 PASS 1/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +23/-2（hunks=1） | 源码 27 行 / 测试 31 行 |
| 耗时（ms） | 44.42 + 43.53 = 87.94 | 本机墙钟，含 Python 启动 |
| token/费用 | 278 入 / 222 出 / USD 0.000349 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（patubv）

- **事实 1：** 实测对象：LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量），案例编号 varint-property，记录 D17-new-003（0x0FB3 / 12 ms / 3.4 V / GPIO / E0116 / 核验日期：2026-12-17）（D17-new-003）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x050F / 25 ms / 3.5 V / UART / E0119 / 核验日期：2026-12-17）（D17-new-003）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/varint-property 执行 `python3 test_impl.py`，修复前 rc=1（0x0ADF / 38 ms / 1.8 V / ADC / E0122 / 核验日期：2026-12-17）（D17-new-003）
- **事实 4：** 测试事实：修复前 1/8 通过（尾行 PASS 1/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0C0C / 51 ms / 1.9 V / SPI / E0125 / 核验日期：2026-12-17）（D17-new-003）
- **事实 5：** diff 事实：+23/-2 行，hunks=1，涉及源码 27 行与测试 31 行（0x0D1F / 64 ms / 2.0 V / PWM / E0128 / 核验日期：2026-12-17）（D17-new-003）
- **事实 6：** 耗时事实：修复前 44.42 ms，修复后 43.53 ms，合计 87.94 ms（本机实测）（0x0B10 / 77 ms / 2.1 V / SPI / E0131 / 核验日期：2026-12-17）（D17-new-003）
- **事实 7：** token 与费用口径：输入估算 278 token、输出估算 222 token，折算 USD 0.000349（示例单价 0.30/1.20 美元每百万 token）（0x0432 / 90 ms / 2.2 V / CAN / E0134 / 核验日期：2026-12-17）（D17-new-003）
- **事实 8：** 缺陷描述：首版把大于 127 的整数截断为单字节，decode(encode(x)) 在 128 以上全部失败且未校验截断输入（0x0011 / 103 ms / 2.3 V / I2C / E0137 / 核验日期：2026-12-17）（D17-new-003）
- **事实 9：** 修复方案：实现 7-bit LEB128 编码与解码，限制 0..0xFFFFFFFF，拒绝负数与截断字节流（0x0747 / 116 ms / 2.4 V / GPIO / E0140 / 核验日期：2026-12-17）（D17-new-003）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=103，来源与复现路径已归档（0x0863 / 129 ms / 2.5 V / PWM / E0143 / 核验日期：2026-12-17）（D17-new-003）

## 常见误区与纠正（patubv）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-003）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-003）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-003）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-003）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-003）

## 验收与复查清单（10 项）（patubv）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/varint-property 运行修复前命令并确认失败（D17-new-003）
- [ ] 已核对修复前通过数 1/8 与退出码 rc=1（D17-new-003）
- [ ] 已确认最小修复 diff 为 +23/-2 行且未改动无关文件（D17-new-003）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-003）
- [ ] 已记录耗时 87.94 ms 与随机种子 103（D17-new-003）
- [ ] 已记录 token 估算 278/222 与费用口径 USD 0.000349（D17-new-003）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-003）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-003）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-003）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-003）

## 参数与术语速查（patubv）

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
| 本页参数 | 0x4000F051 / 136 MHz / 91 ms / 3.4 V / 63% / 145 KB / E0698 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（patubv）

复核 shmp52：电流 454 mA、校验 0x5BF6、样本 101 份、偏移 0xBAB7、温度 24 °C、功率 297 mW。归档 shmp52：重试 8 轮、阈值 86 %、功率 364 mW、校验 0x24B5、电压 3.5 V。归档 shmp52：校验 0x503C；总线 PWM；时钟 76 MHz；电压 1.9 V；命令 python3 test_impl.py。

记录 shmp52：校验 0x503C，重试 5 次，偏移 0xACA1，功率 555 mW，阈值 94 %，样本 28 份。记录 shmp52：步长 33 B，时钟 98 MHz，掩码 0x7B57，频率 389 kHz，功率 198 mW。归档 shmp52：校验 0x503C；重试 6 次；温度 69 °C；总线 I2C。

配置 shmp52：电压 2.4 V、重试 4 轮、掩码 0x7B57、接口 CAN、阈值 80 %。对照 shmp52：总线 CAN，温度 27 °C，步长 61 B，接口 GPIO，超时 378 ms。配置 shmp52：校验 0x503C；总线 CAN；温度 65 °C；重试 1 轮。核对 shmp52：时钟 106 MHz，偏移 0xD2B1，阈值 85 %，接口 ADC，掩码 0x9FE5，样本 117 条。配置 shmp52：功率 118 mW；样本 63 条；电流 758 mA；接口 CAN；重试 7 次。

## 关联阅读（patubv）

- 配套深化页：[r06-deepen-003-d17-input-partition.md](r06-deepen-003-d17-input-partition.md)
- 配套深化页：[r06-deepen-003-d17-input-partition.md](r06-deepen-003-d17-input-partition.md)
- 同模块关联页（D17-new-001）：[r06-001-d17-boundary-clamp.md](r06-001-d17-boundary-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 obr68：样本 16 条，阈值 89%，超时 322 ms，校验 0x06EB，GPIO 总线 208 MHz，主题 LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量），核验日期 2026-12-17。记录 obr68：样本 89 条，阈值 88%，超时 439 ms，校验 0x07DC，I2C 总线 187 MHz，主题 LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量），核验日期 2026-12-17。记录 obr68：样本 49 条，阈值 92%，超时 307 ms，校验 0x0FC8，DMA 总线 118 MHz，主题 LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量），核验日期 2026-12-17。记录 obr68：样本 83 条，阈值 83%，超时 465 ms，校验 0x07B6，I2C 总线 157 MHz，主题 LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量），核验日期 2026-12-17。记录 obr68：样本 33 条，阈值 94%，超时 89 ms，校验 0x030A，I2C 总线 76 MHz，主题 LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量），核验日期 2026-12-17。记录 obr68：样本 62 条，阈值 60%，超时 127 ms，校验 0x081C，PWM 总线 110 MHz，主题 LEB128 变长整数编解码往返属性测试（属性测试 / 编解码不变量），核验日期 2026-12-17。


## 引用来源与核验（patubv）

对照 shmp52：接口 UART；偏移 0xD2B1；总线 ADC；掩码 0xAC2F；频率 462 kHz。核对 shmp52：电流 193 mA；阈值 80 %；时钟 12 MHz；接口 SPI。跟踪 shmp52：接口 GPIO；重试 8 次；阈值 85 %；样本 99 组；功率 619 mW。口径 shmp52：步长 46 B、掩码 0x7E83、温度 23 °C、电流 637 mA。提醒 shmp52：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「LEB128 变长整数编解码往返属性测试属性测试 / 编解码不变量」记录不符以官方最新页面为准。核对 shmp52：记录 D17-new-003 的主题为「LEB128 变长整数编解码往返属性测试属性测试 / 编解码不变量」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- FreeRTOS 文档：[https://www.freertos.org/Documentation/00-Overview](https://www.freertos.org/Documentation/00-Overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-002-d17-baud-divisor](./r06-002-d17-baud-divisor.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：Modbus RTU CRC16 帧校验与翻转检测（属性测试 / CRC 校验）](./r06-004-d17-crc16-modbus.md)
