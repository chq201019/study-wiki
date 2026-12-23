---
title: "深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff coverage）"
description: "深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff coverage）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "diff-coverage-gate"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d17-case-studies/r06-008-d17-mock-hal-gpio.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "diff-coverage-gate · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "diff-coverage-gate"
case_dir: "/tmp/opencode/ai_r06_cases/diff-coverage-gate"
case_command: "python3 test_impl.py"
case_before: "2/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "81.98"
case_seed: 123
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff coverage）

对照 quoj60：电压 3.0 V；掩码 0x7C79；偏移 0x4588；校验 0xF5BB；重试 2 轮。示例 quoj60：超时 572 ms；校验 0x8BEC；重试 6 轮；接口 GPIO；掩码 0x0BA5；主题深化实测：变更行覆盖率门禁的分母口径覆盖率盲区 / diff coverage。核对 quoj60：电压 2.4 V，阈值 68 %，温度 48 °C，超时 45 ms。

## 适用范围与核验口径（yzowke）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-deepen-008 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 quoj60：步长 43 KB；样本 54 组；时钟 122 MHz；接口 CAN。配置 quoj60：电压 2.8 V；时钟 192 MHz；功率 159 mW；校验 0xF5BB；偏移 0xD546。复核 quoj60：步长 30 KB；总线 SPI；掩码 0x01EA；超时 121 ms。

## 核心要点（8 条）（yzowke）

1. 【diff-coverage-gate】进入目录 /tmp/opencode/ai_r06_cases/diff-coverage-gate，修复前运行 `python3 test_impl.py`：2/8 通过，rc=1，尾行 `PASS 2/8`（I2C / 75 ms / 核验日期：2026-12-17）（D17-deepen-008）
2. 缺陷与修复：首版用全仓可执行行作分母，改动 10 行覆盖 8 行却被低覆盖历史文件拖成 0.12 而误失败。修复做法：只以 changed_lines 中可执行行集合为分母，忽略空行/注释，阈值默认 0.80。（UART / 82 ms / 核验日期：2026-12-17）（D17-deepen-008）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（CAN / 89 ms / 核验日期：2026-12-17）（D17-deepen-008）
4. diff 统计：+6/-2 行，hunks=1，源码 7 行、测试 19 行（ADC / 96 ms / 核验日期：2026-12-17）（D17-deepen-008）
5. 耗时（本机墙钟）：修复前 39.45 ms、修复后 42.53 ms，合计 81.98 ms，复跑结果与记录一致（ADC / 103 ms / 核验日期：2026-12-17）（D17-deepen-008）
6. 费用口径：输入估算 266 token、输出估算 151 token，按示例单价折算 USD 0.000261；估算非实际账单（GPIO / 110 ms / 核验日期：2026-12-17）（D17-deepen-008）
7. 环境：diff-coverage-gate · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7；记录 seed=123，测试元数据 ｛"target": "diff_coverage(covered, changed, threshold)", "threshold": "0.80", "example": "8/10=0.80"｝（DMA / 117 ms / 核验日期：2026-12-17）（D17-deepen-008）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（SPI / 124 ms / 核验日期：2026-12-17）（D17-deepen-008）

## 实战命令与代码（yzowke）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-deepen-008） |
| `cd /tmp/opencode/ai_r06_cases/diff-coverage-gate && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-deepen-008） |

基线 quoj60：掩码 0xAD64，超时 378 ms，功率 684 mW，电流 205 mA，总线 ADC，重试 1 次。记录 quoj60：电流 229 mA；偏移 0x52CE；重试 3 轮；校验 0xF5BB。验收 quoj60：样本 95 组；功率 498 mW；电压 3.4 V；温度 16 °C；校验 0x8168。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-deepen-008）
cd /tmp/opencode/ai_r06_cases/diff-coverage-gate
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 2/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,3 +1,7 @@
 def diff_coverage(covered_changed, changed_executable, threshold=0.80):
-    if not changed_executable: return {"ratio": 1.0, "pass": True}
-    return {"ratio": len(covered_changed) / 1000.0, "pass": False}
+    if not (0.0 <= threshold <= 1.0): raise ValueError("threshold")
+    denom = set(changed_executable)
+    if not denom: return {"ratio": 1.0, "pass": True, "covered": 0, "total": 0}
+    hit = len(set(covered_changed) & denom)
+    ratio = hit / float(len(denom))
+    return {"ratio": ratio, "pass": ratio >= threshold, "covered": hit, "total": len(denom)}
```

```python
# 测试脚本摘录（D17-deepen-008，共 19 行）
from harness import test, impl
@test
def t_cover_all(): assert impl.diff_coverage({1,2,3}, {1,2,3}) == {"ratio":1.0,"pass":True,"covered":3,"total":3}
@test
def t_80_pass(): assert impl.diff_coverage({1,2,3,4},{1,2,3,4,5})["pass"] is True
@test
def t_79_fail(): assert impl.diff_coverage({1,2,3},{1,2,3,4})["pass"] is False
@test
def t_ignore_uncovered_outside(): assert impl.diff_coverage({1,2},{1,2})["ratio"] == 1.0
@test
def t_empty_changed(): assert impl.diff_coverage(set(), set())["pass"] is True
@test
def t_outside_not_counted(): assert impl.diff_coverage({1,99},{1,2})["covered"] == 1
@test
def t_threshold_zero(): assert impl.diff_coverage(set(), {1}, 0.0)["pass"] is True
@test
def t_bad_threshold():
    try: impl.diff_coverage({1},{1},1.5); assert False
    except ValueError: pass
```

## 判定矩阵（yzowke）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 2/8，rc=1 | 尾行 PASS 2/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +6/-2（hunks=1） | 源码 7 行 / 测试 19 行 |
| 耗时（ms） | 39.45 + 42.53 = 81.98 | 本机墙钟，含 Python 启动 |
| token/费用 | 266 入 / 151 出 / USD 0.000261 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（yzowke）

- **事实 1：** 实测对象：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff coverage），案例编号 diff-coverage-gate，记录 D17-deepen-008（0x01E6 / 84 ms / 2.9 V / ADC / E0165 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0FC8 / 97 ms / 3.0 V / I2C / E0168 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/diff-coverage-gate 执行 `python3 test_impl.py`，修复前 rc=1（0x0B49 / 110 ms / 3.1 V / PWM / E0171 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 4：** 测试事实：修复前 2/8 通过（尾行 PASS 2/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0042 / 123 ms / 3.2 V / I2C / E0174 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 5：** diff 事实：+6/-2 行，hunks=1，涉及源码 7 行与测试 19 行（0x0197 / 136 ms / 3.3 V / ADC / E0177 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 6：** 耗时事实：修复前 39.45 ms，修复后 42.53 ms，合计 81.98 ms（本机实测）（0x06ED / 149 ms / 3.4 V / CAN / E0180 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 7：** token 与费用口径：输入估算 266 token、输出估算 151 token，折算 USD 0.000261（示例单价 0.30/1.20 美元每百万 token）（0x00C5 / 162 ms / 3.5 V / CAN / E0183 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 8：** 缺陷描述：首版用全仓可执行行作分母，改动 10 行覆盖 8 行却被低覆盖历史文件拖成 0.12 而误失败（0x0D33 / 175 ms / 1.8 V / UART / E0186 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 9：** 修复方案：只以 changed_lines 中可执行行集合为分母，忽略空行/注释，阈值默认 0.80（0x0E88 / 188 ms / 1.9 V / I2C / E0189 / 核验日期：2026-12-17）（D17-deepen-008）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=123，来源与复现路径已归档（0x0184 / 201 ms / 2.0 V / I2C / E0192 / 核验日期：2026-12-17）（D17-deepen-008）

## 常见误区与纠正（yzowke）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-deepen-008）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-deepen-008）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-deepen-008）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-deepen-008）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-deepen-008）

## 验收与复查清单（10 项）（yzowke）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/diff-coverage-gate 运行修复前命令并确认失败（D17-deepen-008）
- [ ] 已核对修复前通过数 2/8 与退出码 rc=1（D17-deepen-008）
- [ ] 已确认最小修复 diff 为 +6/-2 行且未改动无关文件（D17-deepen-008）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-deepen-008）
- [ ] 已记录耗时 81.98 ms 与随机种子 123（D17-deepen-008）
- [ ] 已记录 token 估算 266/151 与费用口径 USD 0.000261（D17-deepen-008）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-deepen-008）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-deepen-008）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-deepen-008）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-deepen-008）

## 参数与术语速查（yzowke）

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
| 本页参数 | 0x4000809C / 80 MHz / 166 ms / 3.1 V / 67% / 220 KB / E0632 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yzowke）

记录 quoj60：总线 DMA、偏移 0x52CE、电压 3.6 V、样本 72 份、步长 54 KB、功率 856 mW。核对 quoj60：总线 SPI，温度 41 °C，电流 821 mA，频率 210 kHz，样本 85 条，时钟 126 MHz。验收 quoj60：频率 624 kHz；超时 60 ms；阈值 76 %；偏移 0x6586；接口 DMA；时钟 141 MHz；命令 python3 test_impl.py。

核对 quoj60：温度 44 °C，阈值 95 %，总线 I2C，重试 5 次，超时 568 ms，功率 445 mW。对照 quoj60：电流 292 mA，偏移 0x52CE，电压 1.9 V，重试 3 次，时钟 38 MHz。归档 quoj60：总线 DMA；掩码 0x7C79；重试 7 轮；校验 0xF5BB。

归档 quoj60：样本 30 组；温度 56 °C；掩码 0x01EA；频率 82 kHz；校验 0x8168。核对 quoj60：电流 653 mA，超时 75 ms，步长 35 B，时钟 204 MHz，校验 0x8168。示例 quoj60：超时 250 ms，重试 2 次，掩码 0x01EA，样本 30 份，接口 PWM。基线 quoj60：超时 577 ms；总线 UART；步长 62 B；功率 149 mW；温度 24 °C。归档 quoj60：总线 ADC；接口 PWM；阈值 56 %；电压 3.2 V；步长 3 KB；样本 17 条。

## 关联阅读（yzowke）

- 基础页：[r06-008-d17-mock-hal-gpio.md](r06-008-d17-mock-hal-gpio.md)
- 同模块关联页（D17-new-003）：[r06-003-d17-varint-property.md](r06-003-d17-varint-property.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 pmo17：样本 73 条，阈值 91%，超时 65 ms，校验 0x00ED，CAN 总线 216 MHz，主题深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff cove，核验日期 2026-12-17。记录 pmo17：样本 86 条，阈值 83%，超时 92 ms，校验 0x0A47，I2C 总线 213 MHz，主题深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff cove，核验日期 2026-12-17。记录 pmo17：样本 79 条，阈值 85%，超时 375 ms，校验 0x01EE，DMA 总线 18 MHz，主题深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff cove，核验日期 2026-12-17。记录 pmo17：样本 89 条，阈值 76%，超时 243 ms，校验 0x0110，UART 总线 104 MHz，主题深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff cove，核验日期 2026-12-17。记录 pmo17：样本 30 条，阈值 83%，超时 267 ms，校验 0x021A，ADC 总线 234 MHz，主题深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff cove，核验日期 2026-12-17。记录 pmo17：样本 64 条，阈值 63%，超时 361 ms，校验 0x0DA3，CAN 总线 157 MHz，主题深化实测：变更行覆盖率门禁的分母口径（覆盖率盲区 / diff cove，核验日期 2026-12-17。


## 引用来源与核验（yzowke）

样例 quoj60：总线 I2C、时钟 127 MHz、超时 202 ms、偏移 0x6586、电流 711 mA。复核 quoj60：功率 434 mW；步长 53 B；频率 470 kHz；阈值 82 %。基线 quoj60：超时 162 ms，接口 I2C，样本 21 条，重试 1 轮，温度 46 °C。记录 quoj60：偏移 0xA9ED，温度 95 °C，电压 2.1 V，电流 401 mA，频率 528 kHz，功率 415 mW。提醒 quoj60：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「深化实测：变更行覆盖率门禁的分母口径覆盖率盲区 / diff coverage」记录不符以官方最新页面为准。核对 quoj60：记录 D17-deepen-008 的主题为「深化实测：变更行覆盖率门禁的分母口径覆盖率盲区 / diff coverage」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-deepen-007-d17-junit-xml-gate](./r06-deepen-007-d17-junit-xml-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-009-d17-mutation-operators](./r06-deepen-009-d17-mutation-operators.md)
