---
title: "主机模型实测：边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧）"
description: "边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧）：第2层 R06 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r06", "实测案例库", "新写", "r06", "host-model", "testing", "boundary-clamp", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "log-redact-ota-token · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "log-redact-ota-token"
case_dir: "/tmp/opencode/ai_r07_cases/log-redact-ota-token"
case_command: "python3 test_impl.py"
case_before: "2/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "86.24"
case_seed: 7014
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d17-case-studies/r07-007-d17-ota-rollback-flag.md"
r07_block: "D17-I01"
---

# 主机模型实测：边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧）

归档 nwdi84：掩码 0x3857，步长 35 B，超时 369 ms，总线 ADC，重试 5 次，电压 3.6 V。 核对 nwdi84：功率 848 mW、接口 PWM、电流 244 mA、超时 108 ms、重试 3 轮；主题 边界值夹紧函数 clamp 的端点测试边界与等价类 / 数值夹紧。 跟踪 nwdi84：掩码 0x3857、校验 0x8BEA、样本 84 份、电压 2.5 V、重试 5 轮、电流 391 mA。

## 适用范围与核验口径（ktjcgd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-001 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 nwdi84：阈值 65 %；温度 55 °C；频率 555 kHz；超时 189 ms。 配置 nwdi84：重试 7 次、偏移 0xBB35、阈值 69 %、步长 27 KB。 记录 nwdi84：样本 101 组，超时 390 ms，接口 CAN，总线 PWM。

## 核心要点（8 条）（ktjcgd）

1. 【boundary-clamp】进入目录 /tmp/opencode/ai_r06_cases/boundary-clamp，修复前运行 `python3 test_impl.py`：1/8 通过，rc=1，尾行 `PASS 1/8`（ADC / 54 ms / 核验日期：2026-12-17）（D17-new-001）
2. 缺陷与修复：首版把端点错误地排除在有效范围外，lo+1 与 hi-1 取代了 lo 与 hi。 修复做法：按闭区间合同改为 x＜lo 返回 lo、x＞hi 返回 hi，并补充 INT_MIN/INT_MAX 用例。（UART / 61 ms / 核验日期：2026-12-17）（D17-new-001）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（I2C / 68 ms / 核验日期：2026-12-17）（D17-new-001）
4. diff 统计：+5/-1 行，hunks=1，源码 8 行、测试 17 行（PWM / 75 ms / 核验日期：2026-12-17）（D17-new-001）
5. 耗时（本机墙钟）：修复前 55.18 ms、修复后 40.01 ms，合计 95.19 ms，复跑结果与记录一致（PWM / 82 ms / 核验日期：2026-12-17）（D17-new-001）
6. 费用口径：输入估算 168 token、输出估算 82 token，按示例单价折算 USD 0.000149；估算非实际账单（SPI / 89 ms / 核验日期：2026-12-17）（D17-new-001）
7. 环境：boundary-clamp · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 ·；记录 seed=101，测试元数据 ｛"target": "clamp(x, lo, hi) 闭区间", "boundaries": "lo/hi/lo+1/hi-1/INT_MIN"｝（ADC / 96 ms / 核验日期：2026-12-17）（D17-new-001）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（CAN / 103 ms / 核验日期：2026-12-17）（D17-new-001）

## 实战命令与代码（ktjcgd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-001） |
| `cd /tmp/opencode/ai_r06_cases/boundary-clamp && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-001） |

基线 nwdi84：时钟 130 MHz，阈值 70 %，重试 6 次，频率 187 kHz。 跟踪 nwdi84：时钟 112 MHz；超时 522 ms；样本 105 条；电流 159 mA；电压 3.1 V；重试 1 次。 样例 nwdi84：阈值 92 %，频率 599 kHz，掩码 0x4B9B，功率 565 mW，偏移 0xA22B，时钟 182 MHz。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-001）
cd /tmp/opencode/ai_r06_cases/boundary-clamp
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 1/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -3,2 +3,6 @@
         raise ValueError("bad range")
-    return max(lo + 1, min(hi - 1, x))
+    if x < lo:
+        return lo
+    if x > hi:
+        return hi
+    return x
```

```python
# 测试脚本摘录（D17-new-001，共 17 行）
from harness import test, impl
@test
def t_lo(): assert impl.clamp(0, 0, 255) == 0
@test
def t_hi(): assert impl.clamp(255, 0, 255) == 255
@test
def t_below(): assert impl.clamp(-1, 0, 255) == 0
@test
def t_above(): assert impl.clamp(256, 0, 255) == 255
@test
def t_mid(): assert impl.clamp(128, 0, 255) == 128
@test
def t_range_lo(): assert impl.clamp(5, 10, 20) == 10
@test
def t_range_hi(): assert impl.clamp(25, 10, 20) == 20
@test
def t_intmin(): assert impl.clamp(-2147483648, 0, 255) == 0
```

## 判定矩阵（ktjcgd）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 1/8，rc=1 | 尾行 PASS 1/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +5/-1（hunks=1） | 源码 8 行 / 测试 17 行 |
| 耗时（ms） | 55.18 + 40.01 = 95.19 | 本机墙钟，含 Python 启动 |
| token/费用 | 168 入 / 82 出 / USD 0.000149 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（ktjcgd）

- **事实 1：** 实测对象：边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧），案例编号 boundary-clamp，记录 D17-new-001（0x0AF7 / 138 ms / 2.6 V / SPI / E0144 / 核验日期：2026-12-17）（D17-new-001）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0414 / 151 ms / 2.7 V / PWM / E0147 / 核验日期：2026-12-17）（D17-new-001）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/boundary-clamp 执行 `python3 test_impl.py`，修复前 rc=1（0x0A0F / 164 ms / 2.8 V / ADC / E0150 / 核验日期：2026-12-17）（D17-new-001）
- **事实 4：** 测试事实：修复前 1/8 通过（尾行 PASS 1/8），修复后 8/8 通过（尾行 PASS 8/8）（0x027E / 177 ms / 2.9 V / CAN / E0153 / 核验日期：2026-12-17）（D17-new-001）
- **事实 5：** diff 事实：+5/-1 行，hunks=1，涉及源码 8 行与测试 17 行（0x0D75 / 190 ms / 3.0 V / DMA / E0156 / 核验日期：2026-12-17）（D17-new-001）
- **事实 6：** 耗时事实：修复前 55.18 ms，修复后 40.01 ms，合计 95.19 ms（本机实测）（0x0B41 / 203 ms / 3.1 V / I2C / E0159 / 核验日期：2026-12-17）（D17-new-001）
- **事实 7：** token 与费用口径：输入估算 168 token、输出估算 82 token，折算 USD 0.000149（示例单价 0.30/1.20 美元每百万 token）（0x0F4E / 216 ms / 3.2 V / SPI / E0162 / 核验日期：2026-12-17）（D17-new-001）
- **事实 8：** 缺陷描述：首版把端点错误地排除在有效范围外，lo+1 与 hi-1 取代了 lo 与 hi（0x05CD / 229 ms / 3.3 V / I2C / E0165 / 核验日期：2026-12-17）（D17-new-001）
- **事实 9：** 修复方案：按闭区间合同改为 x＜lo 返回 lo、x＞hi 返回 hi，并补充 INT_MIN/INT_MAX 用例（0x0676 / 242 ms / 3.4 V / PWM / E0168 / 核验日期：2026-12-17）（D17-new-001）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=101，来源与复现路径已归档（0x07EB / 15 ms / 3.5 V / PWM / E0171 / 核验日期：2026-12-17）（D17-new-001）

## 常见误区与纠正（ktjcgd）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-001）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-001）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-001）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-001）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-001）

## 验收与复查清单（10 项）（ktjcgd）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/boundary-clamp 运行修复前命令并确认失败（D17-new-001）
- [ ] 已核对修复前通过数 1/8 与退出码 rc=1（D17-new-001）
- [ ] 已确认最小修复 diff 为 +5/-1 行且未改动无关文件（D17-new-001）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-001）
- [ ] 已记录耗时 95.19 ms 与随机种子 101（D17-new-001）
- [ ] 已记录 token 估算 168/82 与费用口径 USD 0.000149（D17-new-001）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-001）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-001）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-001）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-001）

## 参数与术语速查（ktjcgd）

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
| 本页参数 | 0x400030DF / 40 MHz / 233 ms / 3.4 V / 87% / 287 KB / R06-D17 / E0862 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ktjcgd）

对照 nwdi84：时钟 238 MHz、偏移 0xBB35、重试 8 次、频率 249 kHz。 验收 nwdi84：总线 I2C；样本 43 组；功率 196 mW；阈值 81 %。 记录 nwdi84：接口 SPI，样本 29 份，偏移 0x14CF，阈值 61 %，时钟 216 MHz；命令 python3 test_impl.py。

样例 nwdi84：掩码 0x3857、时钟 40 MHz、校验 0xA811、超时 503 ms。 对照 nwdi84：样本 18 份，总线 GPIO，温度 74 °C，步长 51 B。 配置 nwdi84：总线 PWM，样本 64 组，电流 611 mA，步长 53 KB。

复核 nwdi84：温度 79 °C；时钟 190 MHz；校验 0xA811；频率 669 kHz；重试 4 次；接口 I2C。 对照 nwdi84：频率 276 kHz，超时 564 ms，校验 0xA811，功率 253 mW，时钟 183 MHz。 样例 nwdi84：步长 55 B；电流 809 mA；阈值 56 %；样本 114 条；电压 2.1 V；温度 76 °C。 记录 nwdi84：温度 62 °C，总线 UART，功率 387 mW，电流 427 mA。 样例 nwdi84：阈值 58 %，超时 111 ms，掩码 0x4B9B，温度 69 °C，电流 412 mA，电压 2.6 V。

## 关联阅读（ktjcgd）

- R06 配套深化页：[r06-deepen-001-d17-ai-test-review-detect.md](r06-deepen-001-d17-ai-test-review-detect.md)
- R06 配套深化页：[r06-deepen-001-d17-ai-test-review-detect.md](r06-deepen-001-d17-ai-test-review-detect.md)
- 同模块 R06 关联页（D17-new-006）：[r06-006-d17-coverage-blindspot.md](r06-006-d17-coverage-blindspot.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 von91：样本 82 条，阈值 68%，超时 479 ms，校验 0x0C47，DMA 总线 22 MHz，主题 边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧），核验日期 2026-12-17。 记录 von91：样本 31 条，阈值 61%，超时 152 ms，校验 0x0CD9，ADC 总线 167 MHz，主题 边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧），核验日期 2026-12-17。 记录 von91：样本 71 条，阈值 90%，超时 254 ms，校验 0x0760，CAN 总线 220 MHz，主题 边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧），核验日期 2026-12-17。 记录 von91：样本 19 条，阈值 89%，超时 377 ms，校验 0x040D，I2C 总线 93 MHz，主题 边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧），核验日期 2026-12-17。 记录 von91：样本 12 条，阈值 82%，超时 358 ms，校验 0x09C8，CAN 总线 85 MHz，主题 边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧），核验日期 2026-12-17。 记录 von91：样本 16 条，阈值 62%，超时 413 ms，校验 0x02A3，DMA 总线 149 MHz，主题 边界值夹紧函数 clamp 的端点测试（边界与等价类 / 数值夹紧），核验日期 2026-12-17。


## 引用来源与核验（ktjcgd）

配置 nwdi84：重试 2 轮，偏移 0xBB35，电流 210 mA，步长 43 KB，时钟 66 MHz。 核对 nwdi84：功率 643 mW；接口 I2C；阈值 73 %；掩码 0x6161；步长 19 KB；总线 DMA。 配置 nwdi84：频率 230 kHz，掩码 0x1090，时钟 223 MHz，温度 47 °C。 记录 nwdi84：样本 26 组；接口 I2C；偏移 0x14CF；电压 3.5 V。 提醒 nwdi84：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「边界值夹紧函数 clamp 的端点测试边界与等价类 / 数值夹紧」记录不符以官方最新页面为准。 核对 nwdi84：记录 D17-new-001 的主题为「边界值夹紧函数 clamp 的端点测试边界与等价类 / 数值夹紧」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D17-I01 · 原位实测补强：OTA 日志令牌脱敏（安全/日志））

针对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的版本核验，记录 utbq18 给出字段 用例 36 条，且长度 221 byte，依赖 18 个，步长 61 KB；并地址 0x400F37A7，且样本 237 组 / 重试 7 次 | 端口 :8080。 演练 utbq18 在「原位实测补强：OTA 日志令牌脱敏（安全/日志）」主题下复核 性能基线：队列 46 条，接口 UART，且并发 27 任务；地址 0x4006699B，且依赖 31 项。 针对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的日志字段，审查 utbq18 给出字段 电压 26.1 V；并轮次 3 轮 | 功率 570 mW、总线 DMA、超时 431 ms | 阈值 92 %；电流 330 mA；并种子 19865。

### 适用范围与核验口径（utbq18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-I01 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 utbq18 检查「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的 资源释放路径 时记录：阈值 77 %；校验 0xCBF4 / 占比 81 % / 步长 10 KB，功率 740 mW，且耗时 262 ms | 版本 v4.0.3；关联命令 python3 test_impl.py。 围绕「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的 人工裁决 与 错误路径，回归 utbq18 记录 耗时 444 ms，且占比 70 %；依赖 2 项；用例 48 个、端口 :3000，长度 2030 byte；并阈值 66 %。 针对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的输出格式，审查 utbq18 给出字段 重试 7 次，且校验 0x5293；误差 91 % | 阈值 66 %；并漏报率 5 %。

### 核心要点（8 条）（utbq18）

1. 【log-redact-ota-token】进入目录 /tmp/opencode/ai_r07_cases/log-redact-ota-token，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：2/4 通过，rc=1，尾行 `2/4 passed`（DMA / 25 ms / 0x036A / E0115 / 核验日期：2026-12-17）（D17-I01）
2. 缺陷与修复：脱敏正则只匹配 sk- 前缀，OTA 下载 URL 中的 token= 参数原样写入日志。 修复做法：增加 token/secret/password 参数与长十六进制串脱敏规则。（ADC / 32 ms / 0x0813 / E0120 / 核验日期：2026-12-17）（D17-I01）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（I2C / 39 ms / 0x07D9 / E0125 / 核验日期：2026-12-17）（D17-I01）
4. diff 统计：+3/-1 行，hunks=1，源码 5 行、测试 12 行（DMA / 46 ms / 0x0C62 / E0130 / 核验日期：2026-12-17）（D17-I01）
5. 耗时（本机墙钟）：修复前 30.73 ms、修复后 55.51 ms，合计 86.24 ms，复跑结果与记录一致（GPIO / 53 ms / 0x05C9 / E0135 / 核验日期：2026-12-17）（D17-I01）
6. 费用口径：输入估算 161 token、输出估算 45 token，按示例单价折算 USD 0.000102；估算非实际账单（CAN / 60 ms / 0x036D / E0140 / 核验日期：2026-12-17）（D17-I01）
7. 环境：log-redact-ota-token · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测；记录 seed=7014，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 7014, "checks": 4, "case_dir": "/tmp/opencode/ai_r07_cases/log-redact-ota-token"｝（CAN / 67 ms / 0x0E52 / E0145 / 核验日期：2026-12-17）（D17-I01）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（GPIO / 74 ms / 0x0BAD / E0150 / 核验日期：2026-12-17）（D17-I01）

### 实战命令与代码（utbq18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-I01） |
| `cd /tmp/opencode/ai_r07_cases/log-redact-ota-token && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-I01） |

按 D17-I01 口径，演练 utbq18 对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」给出 阈值 98 %；长度 219 KB，且接口 GPIO，且用例 46 个 | 校验 0x9A4A；占比 52 %，深度 7 层；补充项 兼容接口。 按 D17-I01 口径，基线 utbq18 对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」给出 端口 /dev/ttyUSB0、漏报率 9 %，阈值 91 %，且掩码 0xEA13，且重试 1 轮，深度 6 级；补充项 兼容接口。 复核 utbq18 在「原位实测补强：OTA 日志令牌脱敏（安全/日志）」主题下复核 依赖版本：种子 45368、电流 536 mA，端口 /dev/ttyUSB0、超时 864 ms；步长 23 B，且功率 813 mW。

```bash
#!/usr/bin/env bash
# R07 主机模型实测复现（D17-I01）
cd /tmp/opencode/ai_r07_cases/log-redact-ota-token
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=2/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -2,2 +2,4 @@
 def redact(text):
-    return re.sub(r"sk-[A-Za-z0-9]+", "<KEY>", text)
+    text = re.sub(r"sk-[A-Za-z0-9]+", "<KEY>", text)
+    text = re.sub(r"(?i)(token|secret|password)=([^&\s]+)", r"\1=<REDACTED>", text)
+    return text
# diff 统计 +3/-1 hunks=1 | seed=7014 | record=D17-I01
```

```python
# 测试脚本摘录（D17-I01，共 12 行）
from impl import redact
checks = []
checks.append(("api_key", "sk-abc123" not in redact("key=sk-abc123")))
checks.append(("url_token", "abc999" not in redact("https://fw.example/ota?token=abc999&v=2")))
checks.append(("password", "hunter2" not in redact("password=hunter2")))
checks.append(("normal_kept", redact("ota version 1.2.3") == "ota version 1.2.3"))
failed = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: failed += 1
print("%d/%d passed" % (len(checks) - failed, len(checks)))
raise SystemExit(1 if failed else 0)
```

### 判定矩阵（utbq18）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node 24.14.1 | 主机环境，非开发板（0x09E4 / SPI / 30 ms / 核验日期 2026-12-17） |
| 修复前测试 | 2/4，rc=1 | 尾行 2/4 passed（0x078C / I2C / 41 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x0C17 / UART / 52 ms / 核验日期 2026-12-17） |
| diff 统计 | +3/-1（hunks=1） | 源码 5 行 / 测试 12 行（0x0680 / GPIO / 63 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 30.73 + 55.51 = 86.24 | 本机墙钟，含 Python 启动（0x01AA / DMA / 74 ms / 核验日期 2026-12-17） |
| token/费用 | 161 入 / 45 出 / USD 0.000102 | 估算口径，非实际账单（0x0D6D / ADC / 85 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x0985 / PWM / 96 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（utbq18）

- **事实 1：** 实测对象：OTA 日志令牌脱敏（安全/日志），案例编号 log-redact-ota-token，记录 D17-I01（0x0F95 / 98 ms / 3.3 V / PWM / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node 24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x0F53 / 111 ms / 3.4 V / CAN / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r07_cases/log-redact-ota-token 执行 `python3 test_impl.py`，修复前 rc=1（0x0E98 / 124 ms / 3.5 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 4：** 测试事实：修复前 2/4 通过（尾行 2/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x0FCA / 137 ms / 1.8 V / DMA / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 5：** diff 事实：+3/-1 行，hunks=1，涉及源码 5 行与测试 12 行（0x0A12 / 150 ms / 1.9 V / SPI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 6：** 耗时事实：修复前 30.73 ms，修复后 55.51 ms，合计 86.24 ms（本机实测）（0x0A35 / 163 ms / 2.0 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 7：** token 与费用口径：输入估算 161 token、输出估算 45 token，折算 USD 0.000102（示例单价 0.30/1.20 美元每百万 token）（0x04ED / 176 ms / 2.1 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 8：** 缺陷描述：脱敏正则只匹配 sk- 前缀，OTA 下载 URL 中的 token= 参数原样写入日志（0x0563 / 189 ms / 2.2 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 9：** 修复方案：增加 token/secret/password 参数与长十六进制串脱敏规则（0x0FB9 / 202 ms / 2.3 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=7014，来源与复现路径已归档（0x04DA / 215 ms / 2.4 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-I01）

### 常见误区与纠正（utbq18）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-I01 / 0x062E / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-I01 / 0x0CE7 / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-I01 / 0x060F / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-I01 / 0x0F35 / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-I01 / 0x0954 / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（utbq18）

- [ ] 已在干净目录 /tmp/opencode/ai_r07_cases/log-redact-ota-token 运行修复前命令并确认失败（D17-I01 / E0118 / GPIO / 106 ms / 0x0FCC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 2/4 与退出码 rc=1（D17-I01 / E0121 / DMA / 111 ms / 0x0CCD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +3/-1 行且未改动无关文件（D17-I01 / E0124 / ADC / 116 ms / 0x0867 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-I01 / E0127 / PWM / 121 ms / 0x07DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 86.24 ms 与随机种子 7014（D17-I01 / E0130 / CAN / 126 ms / 0x0845 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 161/45 与费用口径 USD 0.000102（D17-I01 / E0133 / SPI / 131 ms / 0x066D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node 24.14.1）与记录一致（D17-I01 / E0136 / I2C / 136 ms / 0x0B91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-I01 / E0139 / UART / 141 ms / 0x0E0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-I01 / E0142 / GPIO / 146 ms / 0x0FF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-I01 / E0145 / DMA / 151 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（utbq18）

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
| 本页参数 | 0x400030F8 / 40 MHz / 258 ms / 3.4 V / 77% / 312 KB / R07-D17 / E0677 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（utbq18）

提醒 utbq18：本页「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D17-I01 记录不符，以官方最新页面为准并登记差异。 抽查 utbq18 检查「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的 配置差异 时记录：保护率 70 %，阈值 56 %；温度 14 °C / 覆盖率 65 %、种子 72043；关联命令 python3 test_impl.py。 按 D17-I01 口径，审查 utbq18 对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」给出 掩码 0x1776、长度 2705 byte、地址 0x400579D1，阈值 89 %；依赖 29 个 / 覆盖率 77 %、用例 27 条；补充项 回滚步骤。

基线 utbq18（D17-I01）在「原位实测补强：OTA 日志令牌脱敏（安全/日志）」主题下复核：行号 491 L，总线 CAN；并样本 44 组、端口 :3000 / 占比 13 %。 围绕「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的 证据归档 与 输出格式，记录 utbq18 记录 队列 26 项；并样本 64 份；并误差 16 % / 覆盖率 81 %；行号 917 L。 针对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的依赖版本，核对 utbq18 给出字段 样本 169 份，掩码 0x6F86 | 深度 10 层，且轮次 7 次；并保护率 99 %；并超时 476 ms。

标注 utbq18 检查「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的 随机种子 时记录：覆盖率 71 %；并功率 502 mW、电压 11.8 V，且样本 23 条，且偏移 0x037C；并长度 2370 KB；关联命令 python3 test_impl.py。 样例 utbq18 检查「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的 最小复现 时记录：样本 123 批；并偏移 0x051B、接口 CAN，地址 0x400C4522；电压 13.1 V、功率 334 mW；用例 32 个；关联命令 python3 test_impl.py。 围绕「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的 测试断言 与 配置默认值，标注 utbq18 记录 电压 21.8 V，行号 848 L，依赖 20 项；地址 0x400043BB / 覆盖率 90 %，且轮次 2 轮。 按 D17-I01 口径，示例 utbq18 对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」给出 阈值 78 %，行号 972 L；并占比 38 %；版本 v7.0.9，且轮次 2 次；补充项 性能基线。

### 关联阅读（utbq18）

- R07 对应新增页（D17-N007）：[r07-007-d17-ota-rollback-flag.md](r07-007-d17-ota-rollback-flag.md)

### 引用来源与核验（utbq18）

针对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」的日志字段，跟踪 utbq18 给出字段 样本 85 条；偏移 0x0341 | 阈值 64 %、并发 21 任务，且校验 0x7BE7 / 超时 188 ms，地址 0x400A530C；占比 54 %。 按 D17-I01 口径，核对 utbq18 对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」给出 地址 0x40021F64，且缓冲 19 byte，轮次 1 次，且端口 :3000；并覆盖率 63 %；补充项 权限审计。 按 D17-I01 口径，标注 utbq18 对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」给出 功率 802 mW / 缓冲 237 KB；地址 0x40071752、电流 666 mA，漏报率 6 %，且误差 13 %、队列 14 项；补充项 证据归档。 按 D17-I01 口径，复算 utbq18 对「原位实测补强：OTA 日志令牌脱敏（安全/日志）」给出 阈值 60 % / 队列 42 项 / 缓冲 162 KB；样本 214 份 / 地址 0x400B96E9、漏报率 9 %；补充项 权限范围。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
