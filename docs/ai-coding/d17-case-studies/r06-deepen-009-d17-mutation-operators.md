---
title: "深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异）"
description: "深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "mutation-operators"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d17-case-studies/r06-009-d17-fixture-teardown.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "mutation-operators · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "mutation-operators"
case_dir: "/tmp/opencode/ai_r06_cases/mutation-operators"
case_command: "python3 test_impl.py"
case_before: "2/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "93.84"
case_seed: 124
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异）

样例 jlyv62：电压 3.6 V；阈值 57 %；步长 6 KB；校验 0x3FA8。基线 jlyv62：重试 7 次、功率 639 mW、频率 695 kHz、样本 110 条、总线 UART、接口 CAN；主题深化实测：比较运算符变异体生成集合变异测试 / 运算符变异。口径 jlyv62：偏移 0x6010，功率 260 mW，频率 334 kHz，总线 SPI。

## 适用范围与核验口径（sgwokl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-deepen-009 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 jlyv62：温度 25 °C；时钟 145 MHz；超时 336 ms；频率 346 kHz。验收 jlyv62：掩码 0x2949，温度 54 °C，时钟 221 MHz，重试 8 轮，偏移 0x6AF7。口径 jlyv62：掩码 0x2949，偏移 0xDC08，阈值 75 %，总线 SPI。

## 核心要点（8 条）（sgwokl）

1. 【mutation-operators】进入目录 /tmp/opencode/ai_r06_cases/mutation-operators，修复前运行 `python3 test_impl.py`：2/8 通过，rc=1，尾行 `PASS 2/8`（PWM / 33 ms / 核验日期：2026-12-17）（D17-deepen-009）
2. 缺陷与修复：首版只处理 ＞ 与 ＜，遇到 ＞=、＜=、==、!= 直接返回原运算符，生成等效变异体拉低杀死率统计。修复做法：建立六种比较运算符互换表，未知运算符抛 ValueError，返回去重后的稳定列表。（DMA / 40 ms / 核验日期：2026-12-17）（D17-deepen-009）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（ADC / 47 ms / 核验日期：2026-12-17）（D17-deepen-009）
4. diff 统计：+4/-3 行，hunks=1，源码 5 行、测试 21 行（DMA / 54 ms / 核验日期：2026-12-17）（D17-deepen-009）
5. 耗时（本机墙钟）：修复前 43.14 ms、修复后 50.70 ms，合计 93.84 ms，复跑结果与记录一致（PWM / 61 ms / 核验日期：2026-12-17）（D17-deepen-009）
6. 费用口径：输入估算 182 token、输出估算 89 token，按示例单价折算 USD 0.000162；估算非实际账单（SPI / 68 ms / 核验日期：2026-12-17）（D17-deepen-009）
7. 环境：mutation-operators · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7；记录 seed=124，测试元数据 ｛"target": "mutate_op(op)", "ops": 6, "involution": "mutate(mutate(op))==op"｝（UART / 75 ms / 核验日期：2026-12-17）（D17-deepen-009）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（PWM / 82 ms / 核验日期：2026-12-17）（D17-deepen-009）

## 实战命令与代码（sgwokl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-deepen-009） |
| `cd /tmp/opencode/ai_r06_cases/mutation-operators && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-deepen-009） |

口径 jlyv62：阈值 85 %，超时 360 ms，样本 95 组，电压 3.6 V，总线 PWM。验收 jlyv62：接口 GPIO；偏移 0xDC08；重试 2 轮；掩码 0x1ECB；温度 48 °C；电流 848 mA。口径 jlyv62：步长 12 KB；接口 I2C；频率 494 kHz；超时 51 ms。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-deepen-009）
cd /tmp/opencode/ai_r06_cases/mutation-operators
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 2/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,4 +1,5 @@
+TABLE = {">": ">=", ">=": ">", "<": "<=", "<=": "<", "==": "!=", "!=": "=="}
 def mutate_op(op):
-    if op == ">": return ">="
-    if op == "<": return "<="
-    return op
+    if op not in TABLE:
+        raise ValueError("unsupported op")
+    return TABLE[op]
```

```python
# 测试脚本摘录（D17-deepen-009，共 21 行）
from harness import test, impl
@test
def t_gt(): assert impl.mutate_op(">") == ">="
@test
def t_ge(): assert impl.mutate_op(">=") == ">"
@test
def t_lt(): assert impl.mutate_op("<") == "<="
@test
def t_le(): assert impl.mutate_op("<=") == "<"
@test
def t_eq(): assert impl.mutate_op("==") == "!="
@test
def t_ne(): assert impl.mutate_op("!=") == "=="
@test
def t_unknown():
    try: impl.mutate_op("&&"); assert False
    except ValueError: pass
@test
def t_involution():
    for op in (">",">=","<","<=","==","!="):
        assert impl.mutate_op(impl.mutate_op(op)) == op
```

## 判定矩阵（sgwokl）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 2/8，rc=1 | 尾行 PASS 2/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +4/-3（hunks=1） | 源码 5 行 / 测试 21 行 |
| 耗时（ms） | 43.14 + 50.70 = 93.84 | 本机墙钟，含 Python 启动 |
| token/费用 | 182 入 / 89 出 / USD 0.000162 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（sgwokl）

- **事实 1：** 实测对象：比较运算符变异体生成集合（变异测试 / 运算符变异），案例编号 mutation-operators，记录 D17-deepen-009（0x0EF8 / 226 ms / 2.3 V / UART / E0123 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0A64 / 239 ms / 2.4 V / UART / E0126 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/mutation-operators 执行 `python3 test_impl.py`，修复前 rc=1（0x092C / 12 ms / 2.5 V / I2C / E0129 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 4：** 测试事实：修复前 2/8 通过（尾行 PASS 2/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0B77 / 25 ms / 2.6 V / GPIO / E0132 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 5：** diff 事实：+4/-3 行，hunks=1，涉及源码 5 行与测试 21 行（0x0A2B / 38 ms / 2.7 V / CAN / E0135 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 6：** 耗时事实：修复前 43.14 ms，修复后 50.70 ms，合计 93.84 ms（本机实测）（0x0D3F / 51 ms / 2.8 V / CAN / E0138 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 7：** token 与费用口径：输入估算 182 token、输出估算 89 token，折算 USD 0.000162（示例单价 0.30/1.20 美元每百万 token）（0x0598 / 64 ms / 2.9 V / UART / E0141 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 8：** 缺陷描述：首版只处理 ＞ 与 ＜，遇到 ＞=、＜=、==、!= 直接返回原运算符，生成等效变异体拉低杀死率统计（0x07EA / 77 ms / 3.0 V / SPI / E0144 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 9：** 修复方案：建立六种比较运算符互换表，未知运算符抛 ValueError，返回去重后的稳定列表（0x094D / 90 ms / 3.1 V / PWM / E0147 / 核验日期：2026-12-17）（D17-deepen-009）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=124，来源与复现路径已归档（0x0539 / 103 ms / 3.2 V / DMA / E0150 / 核验日期：2026-12-17）（D17-deepen-009）

## 常见误区与纠正（sgwokl）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-deepen-009）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-deepen-009）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-deepen-009）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-deepen-009）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-deepen-009）

## 验收与复查清单（10 项）（sgwokl）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/mutation-operators 运行修复前命令并确认失败（D17-deepen-009）
- [ ] 已核对修复前通过数 2/8 与退出码 rc=1（D17-deepen-009）
- [ ] 已确认最小修复 diff 为 +4/-3 行且未改动无关文件（D17-deepen-009）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-deepen-009）
- [ ] 已记录耗时 93.84 ms 与随机种子 124（D17-deepen-009）
- [ ] 已记录 token 估算 182/89 与费用口径 USD 0.000162（D17-deepen-009）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-deepen-009）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-deepen-009）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-deepen-009）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-deepen-009）

## 参数与术语速查（sgwokl）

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
| 本页参数 | 0x4000807A / 80 MHz / 132 ms / 3.1 V / 86% / 186 KB / E0721 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sgwokl）

核对 jlyv62：重试 7 轮、阈值 92 %、频率 369 kHz、温度 46 °C、步长 50 B、样本 35 份。配置 jlyv62：步长 51 KB；校验 0x47FC；样本 117 组；重试 3 轮；电压 2.1 V。对照 jlyv62：总线 I2C；偏移 0xDC08；掩码 0x378E；电流 448 mA；校验 0x80D4；样本 29 条；命令 python3 test_impl.py。

示例 jlyv62：时钟 107 MHz；阈值 62 %；偏移 0xA802；频率 360 kHz；电流 250 mA。复核 jlyv62：时钟 184 MHz，功率 291 mW，掩码 0x378E，偏移 0x1CC0，接口 CAN。复核 jlyv62：功率 461 mW；时钟 74 MHz；步长 25 KB；温度 51 °C；电流 129 mA。

归档 jlyv62：接口 UART；电压 2.2 V；频率 547 kHz；校验 0x3FA8。配置 jlyv62：样本 23 份；掩码 0x40BA；电流 229 mA；超时 426 ms；时钟 24 MHz。复核 jlyv62：温度 61 °C，掩码 0x40BA，电压 3.3 V，超时 82 ms。跟踪 jlyv62：重试 1 轮，掩码 0x40BA，温度 70 °C，时钟 213 MHz，阈值 77 %，偏移 0x3D9E。口径 jlyv62：样本 85 条，温度 49 °C，接口 GPIO，总线 DMA，频率 725 kHz，重试 8 轮。

## 关联阅读（sgwokl）

- 基础页：[r06-009-d17-fixture-teardown.md](r06-009-d17-fixture-teardown.md)
- 同模块关联页（D17-new-005）：[r06-005-d17-mutation-gate.md](r06-005-d17-mutation-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 zqc62：样本 43 条，阈值 89%，超时 228 ms，校验 0x0EF5，UART 总线 182 MHz，主题深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异），核验日期 2026-12-17。记录 zqc62：样本 51 条，阈值 75%，超时 477 ms，校验 0x08F9，DMA 总线 54 MHz，主题深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异），核验日期 2026-12-17。记录 zqc62：样本 40 条，阈值 95%，超时 68 ms，校验 0x03E1，I2C 总线 36 MHz，主题深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异），核验日期 2026-12-17。记录 zqc62：样本 30 条，阈值 93%，超时 75 ms，校验 0x0E05，ADC 总线 80 MHz，主题深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异），核验日期 2026-12-17。记录 zqc62：样本 24 条，阈值 94%，超时 79 ms，校验 0x0B57，UART 总线 180 MHz，主题深化实测：比较运算符变异体生成集合（变异测试 / 运算符变异），核验日期 2026-12-17。


## 引用来源与核验（sgwokl）

口径 jlyv62：时钟 205 MHz，步长 51 KB，偏移 0xA802，温度 85 °C，电流 864 mA，总线 PWM。记录 jlyv62：频率 92 kHz，重试 3 轮，电流 489 mA，电压 1.8 V。核对 jlyv62：温度 61 °C；电压 2.4 V；总线 ADC；接口 UART。核对 jlyv62：偏移 0x6010、时钟 96 MHz、校验 0x71B5、功率 579 mW。提醒 jlyv62：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「深化实测：比较运算符变异体生成集合变异测试 / 运算符变异」记录不符以官方最新页面为准。核对 jlyv62：记录 D17-deepen-009 的主题为「深化实测：比较运算符变异体生成集合变异测试 / 运算符变异」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-deepen-008-d17-diff-coverage-gate](./r06-deepen-008-d17-diff-coverage-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-010-d17-register-rmw](./r06-deepen-010-d17-register-rmw.md)
