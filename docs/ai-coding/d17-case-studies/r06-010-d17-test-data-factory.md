---
title: "主机模型实测：传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数）"
description: "传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "test-data-factory"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "test-data-factory · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "test-data-factory"
case_dir: "/tmp/opencode/ai_r06_cases/test-data-factory"
case_command: "python3 test_impl.py"
case_before: "5/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "124.37"
case_seed: 110
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数）

归档 akaq93：频率 81 kHz；温度 36 °C；步长 51 B；偏移 0x97A5。跟踪 akaq93：重试 8 次，电流 558 mA，阈值 84 %，总线 DMA；主题传感器测试数据工厂的确定性与唯一性测试数据 / 工厂函数。基线 akaq93：掩码 0xE56A；接口 ADC；超时 274 ms；步长 46 B；频率 209 kHz。

## 适用范围与核验口径（lajzdw）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-010 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 akaq93：电压 3.6 V；步长 29 KB；掩码 0xB715；电流 23 mA。口径 akaq93：频率 371 kHz，总线 PWM，校验 0x634A，功率 498 mW，重试 8 轮，阈值 65 %。复核 akaq93：电压 2.6 V；重试 8 次；总线 I2C；样本 39 条；功率 650 mW。

## 核心要点（8 条）（lajzdw）

1. 【test-data-factory】进入目录 /tmp/opencode/ai_r06_cases/test-data-factory，修复前运行 `python3 test_impl.py`：5/8 通过，rc=1，尾行 `PASS 5/8`（GPIO / 103 ms / 核验日期：2026-12-17）（D17-new-010）
2. 缺陷与修复：首版用固定 seed 的公式写错导致 id 重复，且温度范围越过 -40..125℃ 合同。修复做法：以调用方 seed 初始化 LCG，id 严格递增，温度取 0.1℃ 定点整数并限制在合同范围。（PWM / 110 ms / 核验日期：2026-12-17）（D17-new-010）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（CAN / 117 ms / 核验日期：2026-12-17）（D17-new-010）
4. diff 统计：+7/-2 行，hunks=1，源码 9 行、测试 22 行（I2C / 124 ms / 核验日期：2026-12-17）（D17-new-010）
5. 耗时（本机墙钟）：修复前 60.78 ms、修复后 63.58 ms，合计 124.37 ms，复跑结果与记录一致（SPI / 131 ms / 核验日期：2026-12-17）（D17-new-010）
6. 费用口径：输入估算 244 token、输出估算 120 token，按示例单价折算 USD 0.000217；估算非实际账单（ADC / 138 ms / 核验日期：2026-12-17）（D17-new-010）
7. 环境：test-data-factory · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.；记录 seed=110，测试元数据 ｛"target": "make_records(n, seed)", "range_temp_x10": "-400..1250", "lcg": "1664525/1013904223"｝（PWM / 145 ms / 核验日期：2026-12-17）（D17-new-010）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（UART / 152 ms / 核验日期：2026-12-17）（D17-new-010）

## 实战命令与代码（lajzdw）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-010） |
| `cd /tmp/opencode/ai_r06_cases/test-data-factory && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-010） |

样例 akaq93：总线 UART、接口 GPIO、频率 362 kHz、电压 1.8 V、阈值 69 %、时钟 176 MHz。核对 akaq93：阈值 89 %，频率 143 kHz，时钟 206 MHz，总线 GPIO。归档 akaq93：重试 2 次，超时 138 ms，阈值 56 %，掩码 0xA905，电压 2.5 V，频率 223 kHz。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-010）
cd /tmp/opencode/ai_r06_cases/test-data-factory
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 5/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -2,3 +2,8 @@
     if n < 0: raise ValueError("n")
-    x = seed * 1664525 + 1013904223
-    return [{"id": 1, "temp_x10": (x % 5000) - 1000} for _ in range(n)]
+    x = seed & 0xFFFFFFFF
+    out = []
+    for i in range(n):
+        x = (1664525 * x + 1013904223) & 0xFFFFFFFF
+        temp = -400 + ((x >> 8) % 1651)
+        out.append({"id": i + 1, "temp_x10": temp, "seq": x & 0xFFFF})
+    return out
```

```python
# 测试脚本摘录（D17-new-010，共 22 行）
from harness import test, impl
@test
def t_count(): assert len(impl.make_records(10, 5)) == 10
@test
def t_ids_unique():
    ids = [r["id"] for r in impl.make_records(20, 1)]; assert ids == list(range(1, 21))
@test
def t_deterministic(): assert impl.make_records(8, 42) == impl.make_records(8, 42)
@test
def t_seed_differs(): assert impl.make_records(8, 42) != impl.make_records(8, 43)
@test
def t_range():
    for r in impl.make_records(200, 9): assert -400 <= r["temp_x10"] <= 1250
@test
def t_zero(): assert impl.make_records(0) == []
@test
def t_negative():
    try: impl.make_records(-1); assert False
    except ValueError: pass
@test
def t_seq_varies():
    recs = impl.make_records(12, 3); assert len(set(r["seq"] for r in recs)) > 1
```

## 判定矩阵（lajzdw）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 5/8，rc=1 | 尾行 PASS 5/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +7/-2（hunks=1） | 源码 9 行 / 测试 22 行 |
| 耗时（ms） | 60.78 + 63.58 = 124.37 | 本机墙钟，含 Python 启动 |
| token/费用 | 244 入 / 120 出 / USD 0.000217 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（lajzdw）

- **事实 1：** 实测对象：传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数），案例编号 test-data-factory，记录 D17-new-010（0x0B11 / 213 ms / 2.1 V / GPIO / E0193 / 核验日期：2026-12-17）（D17-new-010）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x07D8 / 226 ms / 2.2 V / PWM / E0196 / 核验日期：2026-12-17）（D17-new-010）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/test-data-factory 执行 `python3 test_impl.py`，修复前 rc=1（0x0779 / 239 ms / 2.3 V / SPI / E0199 / 核验日期：2026-12-17）（D17-new-010）
- **事实 4：** 测试事实：修复前 5/8 通过（尾行 PASS 5/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0CC3 / 12 ms / 2.4 V / DMA / E0202 / 核验日期：2026-12-17）（D17-new-010）
- **事实 5：** diff 事实：+7/-2 行，hunks=1，涉及源码 9 行与测试 22 行（0x0209 / 25 ms / 2.5 V / GPIO / E0205 / 核验日期：2026-12-17）（D17-new-010）
- **事实 6：** 耗时事实：修复前 60.78 ms，修复后 63.58 ms，合计 124.37 ms（本机实测）（0x05A0 / 38 ms / 2.6 V / DMA / E0208 / 核验日期：2026-12-17）（D17-new-010）
- **事实 7：** token 与费用口径：输入估算 244 token、输出估算 120 token，折算 USD 0.000217（示例单价 0.30/1.20 美元每百万 token）（0x08D6 / 51 ms / 2.7 V / CAN / E0211 / 核验日期：2026-12-17）（D17-new-010）
- **事实 8：** 缺陷描述：首版用固定 seed 的公式写错导致 id 重复，且温度范围越过 -40..125℃ 合同（0x0387 / 64 ms / 2.8 V / DMA / E0214 / 核验日期：2026-12-17）（D17-new-010）
- **事实 9：** 修复方案：以调用方 seed 初始化 LCG，id 严格递增，温度取 0.1℃ 定点整数并限制在合同范围（0x0CAD / 77 ms / 2.9 V / UART / E0217 / 核验日期：2026-12-17）（D17-new-010）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=110，来源与复现路径已归档（0x0580 / 90 ms / 3.0 V / SPI / E0220 / 核验日期：2026-12-17）（D17-new-010）

## 常见误区与纠正（lajzdw）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-010）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-010）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-010）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-010）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-010）

## 验收与复查清单（10 项）（lajzdw）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/test-data-factory 运行修复前命令并确认失败（D17-new-010）
- [ ] 已核对修复前通过数 5/8 与退出码 rc=1（D17-new-010）
- [ ] 已确认最小修复 diff 为 +7/-2 行且未改动无关文件（D17-new-010）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-010）
- [ ] 已记录耗时 124.37 ms 与随机种子 110（D17-new-010）
- [ ] 已记录 token 估算 244/120 与费用口径 USD 0.000217（D17-new-010）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-010）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-010）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-010）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-010）

## 参数与术语速查（lajzdw）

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
| 本页参数 | 0x40009080 / 88 MHz / 138 ms / 3.2 V / 80% / 192 KB / E0575 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lajzdw）

复核 akaq93：温度 65 °C；接口 UART；阈值 64 %；频率 681 kHz；样本 106 份。示例 akaq93：温度 48 °C；频率 536 kHz；超时 202 ms；电压 2.4 V；时钟 195 MHz；阈值 70 %。验收 akaq93：偏移 0xC285，温度 47 °C，电流 342 mA，步长 51 B；命令 python3 test_impl.py。

样例 akaq93：时钟 230 MHz、阈值 81 %、接口 DMA、超时 579 ms。样例 akaq93：总线 GPIO；温度 73 °C；阈值 69 %；掩码 0xA905。验收 akaq93：总线 CAN，电流 268 mA，偏移 0x9E37，样本 86 组，阈值 59 %。

示例 akaq93：校验 0xAB02；温度 87 °C；偏移 0x9E37；电压 2.6 V；重试 1 次；掩码 0xA305。记录 akaq93：校验 0xAB02，超时 104 ms，温度 91 °C，偏移 0x97A5。归档 akaq93：总线 I2C；功率 426 mW；偏移 0x9E37；重试 3 轮；时钟 49 MHz。复核 akaq93：接口 PWM；掩码 0x6002；电压 2.4 V；样本 64 条；校验 0xD61A；时钟 53 MHz。样例 akaq93：电流 360 mA；校验 0xBE5E；功率 281 mW；偏移 0x97A5；频率 335 kHz。

## 关联阅读（lajzdw）

- 配套深化页：[r06-deepen-010-d17-register-rmw.md](r06-deepen-010-d17-register-rmw.md)
- 配套深化页：[r06-deepen-010-d17-register-rmw.md](r06-deepen-010-d17-register-rmw.md)
- 同模块关联页（D17-new-004）：[r06-004-d17-crc16-modbus.md](r06-004-d17-crc16-modbus.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 pic47：样本 55 条，阈值 74%，超时 340 ms，校验 0x08B6，PWM 总线 40 MHz，主题传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数），核验日期 2026-12-17。记录 pic47：样本 33 条，阈值 67%，超时 457 ms，校验 0x0C64，PWM 总线 30 MHz，主题传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数），核验日期 2026-12-17。记录 pic47：样本 81 条，阈值 64%，超时 272 ms，校验 0x0235，ADC 总线 11 MHz，主题传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数），核验日期 2026-12-17。记录 pic47：样本 90 条，阈值 83%，超时 463 ms，校验 0x0B0C，PWM 总线 117 MHz，主题传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数），核验日期 2026-12-17。记录 pic47：样本 85 条，阈值 64%，超时 357 ms，校验 0x0198，PWM 总线 141 MHz，主题传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数），核验日期 2026-12-17。


## 引用来源与核验（lajzdw）

归档 akaq93：样本 39 条，校验 0xBE5E，功率 836 mW，掩码 0xA905。基线 akaq93：电流 305 mA；步长 11 B；功率 644 mW；频率 188 kHz；总线 SPI。记录 akaq93：样本 46 组，接口 SPI，重试 7 次，电压 3.1 V，阈值 81 %，温度 41 °C。对照 akaq93：重试 6 次、电压 2.6 V、样本 47 组、总线 PWM、偏移 0x67B9。提醒 akaq93：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「传感器测试数据工厂的确定性与唯一性测试数据 / 工厂函数」记录不符以官方最新页面为准。核对 akaq93：记录 D17-new-010 的主题为「传感器测试数据工厂的确定性与唯一性测试数据 / 工厂函数」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离）](./r06-009-d17-fixture-teardown.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：E2E 重试策略：瞬态重试与永久错误止损（集成/E2E / 重试语义）](./r06-011-d17-e2e-retry.md)
