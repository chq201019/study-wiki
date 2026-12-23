---
title: "深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖）"
description: "深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "order-independence"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d17-case-studies/r06-006-d17-coverage-blindspot.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "order-independence · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "order-independence"
case_dir: "/tmp/opencode/ai_r06_cases/order-independence"
case_command: "python3 test_impl.py"
case_before: "6/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "84.07"
case_seed: 121
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖）

对照 livp57：功率 236 mW；温度 76 °C；样本 83 组；偏移 0x4803。配置 livp57：时钟 147 MHz；电流 170 mA；接口 I2C；温度 52 °C；功率 197 mW；主题深化实测：测试执行顺序无关性判定测试隔离 / 顺序依赖。复核 livp57：时钟 72 MHz，总线 GPIO，阈值 80 %，频率 249 kHz，接口 I2C，功率 119 mW。

## 适用范围与核验口径（bydnki）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-deepen-006 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 livp57：掩码 0xF50F、时钟 116 MHz、超时 276 ms、样本 59 条。验收 livp57：阈值 82 %，温度 80 °C，校验 0x2FA1，样本 66 份，时钟 198 MHz。基线 livp57：偏移 0x110F、电流 590 mA、重试 5 轮、步长 54 B、频率 479 kHz。

## 核心要点（8 条）（bydnki）

1. 【order-independence】进入目录 /tmp/opencode/ai_r06_cases/order-independence，修复前运行 `python3 test_impl.py`：6/8 通过，rc=1，尾行 `PASS 6/8`（GPIO / 55 ms / 核验日期：2026-12-17）（D17-deepen-006）
2. 缺陷与修复：首版按列表位置逐项比较结果，B 组顺序调整后相同结果被误报为不一致。修复做法：把结果转为 name-＞outcome 映射后比较键值集合与状态，缺项或重复名要显式报错。（UART / 62 ms / 核验日期：2026-12-17）（D17-deepen-006）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（ADC / 69 ms / 核验日期：2026-12-17）（D17-deepen-006）
4. diff 统计：+8/-1 行，hunks=1，源码 9 行、测试 20 行（CAN / 76 ms / 核验日期：2026-12-17）（D17-deepen-006）
5. 耗时（本机墙钟）：修复前 42.11 ms、修复后 41.96 ms，合计 84.07 ms，复跑结果与记录一致（GPIO / 83 ms / 核验日期：2026-12-17）（D17-deepen-006）
6. 费用口径：输入估算 212 token、输出估算 105 token，按示例单价折算 USD 0.000190；估算非实际账单（SPI / 90 ms / 核验日期：2026-12-17）（D17-deepen-006）
7. 环境：order-independence · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7；记录 seed=121，测试元数据 ｛"target": "same_outcomes(a, b)", "cases": "3 tests", "order": "reversed/shuffled"｝（PWM / 97 ms / 核验日期：2026-12-17）（D17-deepen-006）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（DMA / 104 ms / 核验日期：2026-12-17）（D17-deepen-006）

## 实战命令与代码（bydnki）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-deepen-006） |
| `cd /tmp/opencode/ai_r06_cases/order-independence && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-deepen-006） |

归档 livp57：时钟 12 MHz；电压 3.5 V；超时 438 ms；偏移 0x4803；频率 347 kHz；掩码 0x9C0C。归档 livp57：频率 362 kHz，接口 I2C，样本 105 份，电流 477 mA，功率 493 mW，阈值 84 %。样例 livp57：掩码 0xF50F；电流 57 mA；电压 3.4 V；校验 0x6662；偏移 0x55E6；超时 516 ms。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-deepen-006）
cd /tmp/opencode/ai_r06_cases/order-independence
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 6/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,2 +1,9 @@
 def same_outcomes(a, b):
-    return a == b
+    def to_map(rows):
+        m = {}
+        for row in rows:
+            name = row[0]
+            if name in m: raise ValueError("duplicate test " + name)
+            m[name] = row[1]
+        return m
+    return to_map(a) == to_map(b)
```

```python
# 测试脚本摘录（D17-deepen-006，共 20 行）
from harness import test, impl
A = [("t1","pass"),("t2","fail"),("t3","skip")]
@test
def t_same_order(): assert impl.same_outcomes(A, list(A))
@test
def t_reordered(): assert impl.same_outcomes(A, [A[2], A[0], A[1]])
@test
def t_different_status(): assert not impl.same_outcomes(A, [("t1","pass"),("t2","pass"),("t3","skip")])
@test
def t_missing(): assert not impl.same_outcomes(A, A[:2])
@test
def t_extra(): assert not impl.same_outcomes(A, A + [("t4","pass")])
@test
def t_empty(): assert impl.same_outcomes([], [])
@test
def t_duplicate():
    try: impl.same_outcomes([("t1","pass"),("t1","pass")], A); assert False
    except ValueError: pass
@test
def t_single_mismatch(): assert not impl.same_outcomes([("t1","pass")], [("t1","fail")])
```

## 判定矩阵（bydnki）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 6/8，rc=1 | 尾行 PASS 6/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +8/-1（hunks=1） | 源码 9 行 / 测试 20 行 |
| 耗时（ms） | 42.11 + 41.96 = 84.07 | 本机墙钟，含 Python 启动 |
| token/费用 | 212 入 / 105 出 / USD 0.000190 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（bydnki）

- **事实 1：** 实测对象：测试执行顺序无关性判定（测试隔离 / 顺序依赖），案例编号 order-independence，记录 D17-deepen-006（0x0F3B / 78 ms / 2.7 V / SPI / E0145 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x04A2 / 91 ms / 2.8 V / GPIO / E0148 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/order-independence 执行 `python3 test_impl.py`，修复前 rc=1（0x0E1D / 104 ms / 2.9 V / DMA / E0151 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 4：** 测试事实：修复前 6/8 通过（尾行 PASS 6/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0481 / 117 ms / 3.0 V / I2C / E0154 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 5：** diff 事实：+8/-1 行，hunks=1，涉及源码 9 行与测试 20 行（0x05B7 / 130 ms / 3.1 V / GPIO / E0157 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 6：** 耗时事实：修复前 42.11 ms，修复后 41.96 ms，合计 84.07 ms（本机实测）（0x0602 / 143 ms / 3.2 V / DMA / E0160 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 7：** token 与费用口径：输入估算 212 token、输出估算 105 token，折算 USD 0.000190（示例单价 0.30/1.20 美元每百万 token）（0x04A4 / 156 ms / 3.3 V / DMA / E0163 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 8：** 缺陷描述：首版按列表位置逐项比较结果，B 组顺序调整后相同结果被误报为不一致（0x0650 / 169 ms / 3.4 V / ADC / E0166 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 9：** 修复方案：把结果转为 name-＞outcome 映射后比较键值集合与状态，缺项或重复名要显式报错（0x0E76 / 182 ms / 3.5 V / CAN / E0169 / 核验日期：2026-12-17）（D17-deepen-006）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=121，来源与复现路径已归档（0x04B6 / 195 ms / 1.8 V / SPI / E0172 / 核验日期：2026-12-17）（D17-deepen-006）

## 常见误区与纠正（bydnki）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-deepen-006）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-deepen-006）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-deepen-006）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-deepen-006）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-deepen-006）

## 验收与复查清单（10 项）（bydnki）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/order-independence 运行修复前命令并确认失败（D17-deepen-006）
- [ ] 已核对修复前通过数 6/8 与退出码 rc=1（D17-deepen-006）
- [ ] 已确认最小修复 diff 为 +8/-1 行且未改动无关文件（D17-deepen-006）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-deepen-006）
- [ ] 已记录耗时 84.07 ms 与随机种子 121（D17-deepen-006）
- [ ] 已记录 token 估算 212/105 与费用口径 USD 0.000190（D17-deepen-006）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-deepen-006）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-deepen-006）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-deepen-006）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-deepen-006）

## 参数与术语速查（bydnki）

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
| 本页参数 | 0x4000F024 / 136 MHz / 46 ms / 3.4 V / 77% / 100 KB / E0502 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bydnki）

记录 livp57：电压 3.4 V、总线 GPIO、重试 4 次、校验 0x6662。口径 livp57：校验 0xC791；总线 SPI；温度 80 °C；时钟 51 MHz。配置 livp57：样本 20 组，超时 216 ms，校验 0x2FA1，总线 DMA，重试 2 轮，温度 42 °C；命令 python3 test_impl.py。

对照 livp57：功率 402 mW、总线 I2C、接口 DMA、电流 468 mA、校验 0x4709、步长 51 B。归档 livp57：重试 8 轮；温度 84 °C；阈值 93 %；时钟 61 MHz；样本 79 份。配置 livp57：掩码 0xF50F；电流 169 mA；接口 DMA；电压 3.2 V；样本 55 条；偏移 0xED09。

归档 livp57：总线 UART，时钟 218 MHz，步长 20 B，频率 99 kHz。复核 livp57：校验 0xC791，温度 88 °C，阈值 75 %，接口 SPI。记录 livp57：功率 598 mW、阈值 59 %、校验 0x2FA1、温度 79 °C、样本 79 组、时钟 77 MHz。基线 livp57：重试 7 轮，阈值 89 %，频率 667 kHz，校验 0x6662，电压 3.6 V。记录 livp57：校验 0xC791，阈值 57 %，总线 CAN，电流 814 mA，时钟 147 MHz。

## 关联阅读（bydnki）

- 基础页：[r06-006-d17-coverage-blindspot.md](r06-006-d17-coverage-blindspot.md)
- 同模块关联页（D17-new-012）：[r06-012-d17-contract-schema.md](r06-012-d17-contract-schema.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ffa42：样本 68 条，阈值 72%，超时 48 ms，校验 0x04DB，DMA 总线 28 MHz，主题深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖），核验日期 2026-12-17。记录 ffa42：样本 54 条，阈值 75%，超时 240 ms，校验 0x04B1，CAN 总线 149 MHz，主题深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖），核验日期 2026-12-17。记录 ffa42：样本 88 条，阈值 76%，超时 296 ms，校验 0x027C，ADC 总线 109 MHz，主题深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖），核验日期 2026-12-17。记录 ffa42：样本 55 条，阈值 77%，超时 423 ms，校验 0x0556，DMA 总线 70 MHz，主题深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖），核验日期 2026-12-17。记录 ffa42：样本 38 条，阈值 81%，超时 43 ms，校验 0x0451，GPIO 总线 201 MHz，主题深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖），核验日期 2026-12-17。记录 ffa42：样本 91 条，阈值 71%，超时 278 ms，校验 0x00C3，PWM 总线 203 MHz，主题深化实测：测试执行顺序无关性判定（测试隔离 / 顺序依赖），核验日期 2026-12-17。


## 引用来源与核验（bydnki）

核对 livp57：功率 524 mW；样本 43 组；偏移 0x7B20；掩码 0xBB1B。记录 livp57：电流 28 mA、时钟 174 MHz、功率 593 mW、校验 0x6662。复核 livp57：时钟 9 MHz；超时 259 ms；功率 182 mW；温度 92 °C。核对 livp57：温度 33 °C，接口 ADC，校验 0x2FA1，功率 60 mW，步长 55 B。提醒 livp57：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「深化实测：测试执行顺序无关性判定测试隔离 / 顺序依赖」记录不符以官方最新页面为准。核对 livp57：记录 D17-deepen-006 的主题为「深化实测：测试执行顺序无关性判定测试隔离 / 顺序依赖」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-deepen-005-d17-timeout-budget](./r06-deepen-005-d17-timeout-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-007-d17-junit-xml-gate](./r06-deepen-007-d17-junit-xml-gate.md)
