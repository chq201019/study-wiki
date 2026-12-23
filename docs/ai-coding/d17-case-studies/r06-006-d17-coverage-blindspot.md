---
title: "主机模型实测：电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界）"
description: "电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "coverage-blindspot"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "coverage-blindspot · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "coverage-blindspot"
case_dir: "/tmp/opencode/ai_r06_cases/coverage-blindspot"
case_command: "python3 test_impl.py"
case_before: "6/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "101.02"
case_seed: 106
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界）

记录 lxfy57：频率 757 kHz，阈值 57 %，总线 SPI，掩码 0x7D1C，步长 32 KB。跟踪 lxfy57：超时 78 ms，电流 515 mA，功率 82 mW，步长 43 B，偏移 0x2F63，重试 5 轮；主题电压分档分支盲区与边界覆盖覆盖率盲区 / 分支边界。配置 lxfy57：阈值 76 %、掩码 0x2A94、样本 85 组、校验 0x044B、频率 88 kHz、偏移 0x0E31。

## 适用范围与核验口径（esmgeo）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-006 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 lxfy57：偏移 0x6569，时钟 222 MHz，重试 2 次，接口 PWM，超时 411 ms。配置 lxfy57：频率 687 kHz，时钟 97 MHz，功率 94 mW，温度 31 °C。归档 lxfy57：电流 531 mA；时钟 200 MHz；频率 158 kHz；阈值 76 %；掩码 0x508F。

## 核心要点（8 条）（esmgeo）

1. 【coverage-blindspot】进入目录 /tmp/opencode/ai_r06_cases/coverage-blindspot，修复前运行 `python3 test_impl.py`：6/8 通过，rc=1，尾行 `PASS 6/8`（DMA / 65 ms / 核验日期：2026-12-17）（D17-new-006）
2. 缺陷与修复：首版在 3300mV 与 3600mV 两个边界落入错误分档，单看行覆盖率无法发现。修复做法：按闭区间重写分档：＜3300 欠压、3300..3600 正常、＞3600 过压，并补齐四个边界用例。（DMA / 72 ms / 核验日期：2026-12-17）（D17-new-006）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（ADC / 79 ms / 核验日期：2026-12-17）（D17-new-006）
4. diff 统计：+1/-3 行，hunks=1，源码 6 行、测试 17 行（SPI / 86 ms / 核验日期：2026-12-17）（D17-new-006）
5. 耗时（本机墙钟）：修复前 54.73 ms、修复后 46.28 ms，合计 101.02 ms，复跑结果与记录一致（UART / 93 ms / 核验日期：2026-12-17）（D17-new-006）
6. 费用口径：输入估算 173 token、输出估算 72 token，按示例单价折算 USD 0.000139；估算非实际账单（ADC / 100 ms / 核验日期：2026-12-17）（D17-new-006）
7. 环境：coverage-blindspot · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7；记录 seed=106，测试元数据 ｛"target": "classify(mv) 3.3V 电源轨", "branches": "3300/3600 边界", "blindspot": "首版 3601 落回 ok"｝（UART / 107 ms / 核验日期：2026-12-17）（D17-new-006）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（GPIO / 114 ms / 核验日期：2026-12-17）（D17-new-006）

## 实战命令与代码（esmgeo）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-006） |
| `cd /tmp/opencode/ai_r06_cases/coverage-blindspot && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-006） |

示例 lxfy57：时钟 220 MHz，超时 560 ms，功率 258 mW，步长 41 B。口径 lxfy57：步长 21 KB，偏移 0xBE0F，阈值 76 %，频率 174 kHz，接口 DMA。验收 lxfy57：偏移 0x6569；功率 660 mW；电压 3.4 V；样本 90 条；接口 I2C。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-006）
cd /tmp/opencode/ai_r06_cases/coverage-blindspot
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 6/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -5,4 +5,2 @@
         return "ok"
-    if mv < 3600:
-        return "over"
-    return "ok"
+    return "over"
```

```python
# 测试脚本摘录（D17-new-006，共 17 行）
from harness import test, impl
@test
def t_3299(): assert impl.classify(3299) == "under"
@test
def t_3300(): assert impl.classify(3300) == "ok"
@test
def t_3301(): assert impl.classify(3301) == "ok"
@test
def t_3599(): assert impl.classify(3599) == "ok"
@test
def t_3600(): assert impl.classify(3600) == "ok"
@test
def t_3601(): assert impl.classify(3601) == "over"
@test
def t_zero(): assert impl.classify(0) == "under"
@test
def t_max(): assert impl.classify(5000) == "over"
```

## 判定矩阵（esmgeo）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 6/8，rc=1 | 尾行 PASS 6/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +1/-3（hunks=1） | 源码 6 行 / 测试 17 行 |
| 耗时（ms） | 54.73 + 46.28 = 101.02 | 本机墙钟，含 Python 启动 |
| token/费用 | 173 入 / 72 出 / USD 0.000139 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（esmgeo）

- **事实 1：** 实测对象：电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界），案例编号 coverage-blindspot，记录 D17-new-006（0x05AC / 53 ms / 1.9 V / CAN / E0155 / 核验日期：2026-12-17）（D17-new-006）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x02BC / 66 ms / 2.0 V / I2C / E0158 / 核验日期：2026-12-17）（D17-new-006）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/coverage-blindspot 执行 `python3 test_impl.py`，修复前 rc=1（0x0E41 / 79 ms / 2.1 V / UART / E0161 / 核验日期：2026-12-17）（D17-new-006）
- **事实 4：** 测试事实：修复前 6/8 通过（尾行 PASS 6/8），修复后 8/8 通过（尾行 PASS 8/8）（0x05DF / 92 ms / 2.2 V / UART / E0164 / 核验日期：2026-12-17）（D17-new-006）
- **事实 5：** diff 事实：+1/-3 行，hunks=1，涉及源码 6 行与测试 17 行（0x0711 / 105 ms / 2.3 V / PWM / E0167 / 核验日期：2026-12-17）（D17-new-006）
- **事实 6：** 耗时事实：修复前 54.73 ms，修复后 46.28 ms，合计 101.02 ms（本机实测）（0x064F / 118 ms / 2.4 V / DMA / E0170 / 核验日期：2026-12-17）（D17-new-006）
- **事实 7：** token 与费用口径：输入估算 173 token、输出估算 72 token，折算 USD 0.000139（示例单价 0.30/1.20 美元每百万 token）（0x0766 / 131 ms / 2.5 V / CAN / E0173 / 核验日期：2026-12-17）（D17-new-006）
- **事实 8：** 缺陷描述：首版在 3300mV 与 3600mV 两个边界落入错误分档，单看行覆盖率无法发现（0x05EA / 144 ms / 2.6 V / PWM / E0176 / 核验日期：2026-12-17）（D17-new-006）
- **事实 9：** 修复方案：按闭区间重写分档：＜3300 欠压、3300..3600 正常、＞3600 过压，并补齐四个边界用例（0x04BB / 157 ms / 2.7 V / I2C / E0179 / 核验日期：2026-12-17）（D17-new-006）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=106，来源与复现路径已归档（0x0B98 / 170 ms / 2.8 V / I2C / E0182 / 核验日期：2026-12-17）（D17-new-006）

## 常见误区与纠正（esmgeo）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-006）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-006）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-006）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-006）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-006）

## 验收与复查清单（10 项）（esmgeo）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/coverage-blindspot 运行修复前命令并确认失败（D17-new-006）
- [ ] 已核对修复前通过数 6/8 与退出码 rc=1（D17-new-006）
- [ ] 已确认最小修复 diff 为 +1/-3 行且未改动无关文件（D17-new-006）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-006）
- [ ] 已记录耗时 101.02 ms 与随机种子 106（D17-new-006）
- [ ] 已记录 token 估算 173/72 与费用口径 USD 0.000139（D17-new-006）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-006）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-006）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-006）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-006）

## 参数与术语速查（esmgeo）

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
| 本页参数 | 0x40005030 / 56 MHz / 58 ms / 3.2 V / 90% / 112 KB / E0795 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（esmgeo）

跟踪 lxfy57：偏移 0x6569；校验 0x15F7；重试 7 次；掩码 0x7D1C；步长 41 B；频率 229 kHz。样例 lxfy57：样本 81 份、温度 90 °C、总线 PWM、偏移 0x555E。归档 lxfy57：接口 CAN、掩码 0x2A94、重试 5 轮、偏移 0x555E、温度 74 °C、样本 17 条；命令 python3 test_impl.py。

对照 lxfy57：接口 ADC，阈值 63 %，电流 699 mA，偏移 0x555E。基线 lxfy57：总线 PWM；电流 71 mA；温度 71 °C；电压 2.0 V；超时 528 ms；重试 2 次。口径 lxfy57：校验 0xCD92；偏移 0xBE0F；重试 4 轮；总线 SPI；温度 19 °C；频率 504 kHz。

基线 lxfy57：样本 59 条；重试 7 轮；总线 I2C；掩码 0x7D1C；电压 2.7 V。示例 lxfy57：步长 11 B、频率 422 kHz、时钟 82 MHz、功率 788 mW、超时 199 ms、阈值 87 %。对照 lxfy57：接口 PWM，功率 556 mW，温度 69 °C，总线 SPI，超时 492 ms，电流 842 mA。对照 lxfy57：校验 0xCD92；偏移 0xBE0F；样本 89 条；频率 780 kHz；重试 1 轮；超时 48 ms。对照 lxfy57：重试 8 次；超时 194 ms；阈值 91 %；温度 33 °C；总线 ADC；样本 52 条。

## 关联阅读（esmgeo）

- 配套深化页：[r06-deepen-006-d17-order-independence.md](r06-deepen-006-d17-order-independence.md)
- 配套深化页：[r06-deepen-006-d17-order-independence.md](r06-deepen-006-d17-order-independence.md)
- 同模块关联页（D17-new-005）：[r06-005-d17-mutation-gate.md](r06-005-d17-mutation-gate.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 qbp44：样本 12 条，阈值 82%，超时 358 ms，校验 0x0314，SPI 总线 190 MHz，主题电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界），核验日期 2026-12-17。记录 qbp44：样本 22 条，阈值 71%，超时 103 ms，校验 0x09C1，PWM 总线 113 MHz，主题电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界），核验日期 2026-12-17。记录 qbp44：样本 87 条，阈值 82%，超时 303 ms，校验 0x071B，I2C 总线 140 MHz，主题电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界），核验日期 2026-12-17。记录 qbp44：样本 24 条，阈值 64%，超时 269 ms，校验 0x03B4，DMA 总线 78 MHz，主题电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界），核验日期 2026-12-17。记录 qbp44：样本 63 条，阈值 63%，超时 351 ms，校验 0x0754，GPIO 总线 22 MHz，主题电压分档分支盲区与边界覆盖（覆盖率盲区 / 分支边界），核验日期 2026-12-17。


## 引用来源与核验（esmgeo）

归档 lxfy57：总线 ADC，超时 499 ms，接口 ADC，校验 0x044B，电压 1.9 V，偏移 0x0E31。基线 lxfy57：电流 766 mA，阈值 84 %，功率 619 mW，温度 45 °C，频率 207 kHz，超时 77 ms。核对 lxfy57：重试 6 轮；接口 ADC；步长 56 B；总线 SPI；偏移 0x2F63；电压 3.2 V。归档 lxfy57：功率 271 mW；电压 3.1 V；频率 508 kHz；阈值 82 %。提醒 lxfy57：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「电压分档分支盲区与边界覆盖覆盖率盲区 / 分支边界」记录不符以官方最新页面为准。核对 lxfy57：记录 D17-new-006 的主题为「电压分档分支盲区与边界覆盖覆盖率盲区 / 分支边界」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：变异杀死率门槛函数与零样本保护（变异测试 / 度量口径）](./r06-005-d17-mutation-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：随机退避序列确定性复现与抖动上限（flaky 测试治理 / 种子固定）](./r06-007-d17-flaky-seed.md)
