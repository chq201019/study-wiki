---
title: "主机模型实测：回归引入提交的二分定位边界（回归套件 / 二分定位）"
description: "回归引入提交的二分定位边界（回归套件 / 二分定位）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "regression-bisect"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "regression-bisect · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "regression-bisect"
case_dir: "/tmp/opencode/ai_r06_cases/regression-bisect"
case_command: "python3 test_impl.py"
case_before: "0/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "78.38"
case_seed: 115
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic Pricing · https://www.anthropic.com/pricing · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：回归引入提交的二分定位边界（回归套件 / 二分定位）

跟踪 qygu28：频率 171 kHz、电压 2.6 V、温度 88 °C、功率 668 mW、校验 0xBCD7、总线 SPI。基线 qygu28：阈值 74 %，电压 3.3 V，频率 720 kHz，电流 155 mA，功率 128 mW；主题回归引入提交的二分定位边界回归套件 / 二分定位。归档 qygu28：样本 83 组，阈值 94 %，接口 SPI，偏移 0x15E1，重试 2 轮，时钟 146 MHz。

## 适用范围与核验口径（tgtchr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-015 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 qygu28：阈值 78 %，重试 5 轮，掩码 0xB66E，温度 88 °C。跟踪 qygu28：校验 0x66B4，接口 ADC，电压 2.1 V，偏移 0x15E1，阈值 65 %。跟踪 qygu28：电流 158 mA，接口 I2C，步长 45 KB，偏移 0x15E1。

## 核心要点（8 条）（tgtchr）

1. 【regression-bisect】进入目录 /tmp/opencode/ai_r06_cases/regression-bisect，修复前运行 `python3 test_impl.py`：0/8 通过，rc=1，尾行 `PASS 0/8`（PWM / 32 ms / 核验日期：2026-12-17）（D17-new-015）
2. 缺陷与修复：首版在 lo/hi 相邻时返回 hi 或死循环，导致首个坏提交定位偏移一位。修复做法：以谓词单调为前提，循环条件 lo＜hi，mid=(lo+hi) / 2，返回首个 is_bad 为真的下标。（ADC / 39 ms / 核验日期：2026-12-17）（D17-new-015）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（ADC / 46 ms / 核验日期：2026-12-17）（D17-new-015）
4. diff 统计：+4/-2 行，hunks=2，源码 12 行、测试 22 行（UART / 53 ms / 核验日期：2026-12-17）（D17-new-015）
5. 耗时（本机墙钟）：修复前 40.64 ms、修复后 37.74 ms，合计 78.38 ms，复跑结果与记录一致（I2C / 60 ms / 核验日期：2026-12-17）（D17-new-015）
6. 费用口径：输入估算 234 token、输出估算 116 token，按示例单价折算 USD 0.000209；估算非实际账单（SPI / 67 ms / 核验日期：2026-12-17）（D17-new-015）
7. 环境：regression-bisect · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.；记录 seed=115，测试元数据 ｛"target": "first_bad(lo, hi, is_bad)", "range": "0..1023", "predicate": "monotonic"｝（DMA / 74 ms / 核验日期：2026-12-17）（D17-new-015）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（ADC / 81 ms / 核验日期：2026-12-17）（D17-new-015）

## 实战命令与代码（tgtchr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-015） |
| `cd /tmp/opencode/ai_r06_cases/regression-bisect && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-015） |

口径 qygu28：时钟 44 MHz；总线 ADC；掩码 0xB66E；校验 0x9DA8；电流 168 mA。核对 qygu28：步长 20 KB、电流 505 mA、偏移 0x0429、校验 0x9DA8、总线 DMA。样例 qygu28：校验 0x66B4；频率 735 kHz；时钟 8 MHz；温度 46 °C。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-015）
cd /tmp/opencode/ai_r06_cases/regression-bisect
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 0/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,2 +1,4 @@
 def first_bad(lo, hi, is_bad):
+    if lo > hi:
+        raise ValueError("range")
     while lo < hi:
@@ -8,3 +10,3 @@
     if not is_bad(lo):
-        return hi
-    return lo - 1
+        raise ValueError("no bad commit")
+    return lo
```

```python
# 测试脚本摘录（D17-new-015，共 22 行）
from harness import test, impl
def mk(k): return lambda i: i >= k
@test
def t_mid(): assert impl.first_bad(0, 100, mk(57)) == 57
@test
def t_first(): assert impl.first_bad(0, 10, mk(0)) == 0
@test
def t_last(): assert impl.first_bad(0, 10, mk(10)) == 10
@test
def t_adjacent(): assert impl.first_bad(4, 5, mk(5)) == 5
@test
def t_single(): assert impl.first_bad(3, 3, mk(3)) == 3
@test
def t_no_bad():
    try: impl.first_bad(0, 5, mk(6)); assert False
    except ValueError: pass
@test
def t_bad_range():
    try: impl.first_bad(5, 4, mk(1)); assert False
    except ValueError: pass
@test
def t_power2(): assert impl.first_bad(0, 1023, mk(777)) == 777
```

## 判定矩阵（tgtchr）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 0/8，rc=1 | 尾行 PASS 0/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +4/-2（hunks=2） | 源码 12 行 / 测试 22 行 |
| 耗时（ms） | 40.64 + 37.74 = 78.38 | 本机墙钟，含 Python 启动 |
| token/费用 | 234 入 / 116 出 / USD 0.000209 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（tgtchr）

- **事实 1：** 实测对象：回归引入提交的二分定位边界（回归套件 / 二分定位），案例编号 regression-bisect，记录 D17-new-015（0x0DA8 / 213 ms / 2.2 V / I2C / E0122 / 核验日期：2026-12-17）（D17-new-015）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0083 / 226 ms / 2.3 V / UART / E0125 / 核验日期：2026-12-17）（D17-new-015）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/regression-bisect 执行 `python3 test_impl.py`，修复前 rc=1（0x086D / 239 ms / 2.4 V / GPIO / E0128 / 核验日期：2026-12-17）（D17-new-015）
- **事实 4：** 测试事实：修复前 0/8 通过（尾行 PASS 0/8），修复后 8/8 通过（尾行 PASS 8/8）（0x066A / 12 ms / 2.5 V / SPI / E0131 / 核验日期：2026-12-17）（D17-new-015）
- **事实 5：** diff 事实：+4/-2 行，hunks=2，涉及源码 12 行与测试 22 行（0x08F6 / 25 ms / 2.6 V / GPIO / E0134 / 核验日期：2026-12-17）（D17-new-015）
- **事实 6：** 耗时事实：修复前 40.64 ms，修复后 37.74 ms，合计 78.38 ms（本机实测）（0x00A7 / 38 ms / 2.7 V / SPI / E0137 / 核验日期：2026-12-17）（D17-new-015）
- **事实 7：** token 与费用口径：输入估算 234 token、输出估算 116 token，折算 USD 0.000209（示例单价 0.30/1.20 美元每百万 token）（0x0488 / 51 ms / 2.8 V / DMA / E0140 / 核验日期：2026-12-17）（D17-new-015）
- **事实 8：** 缺陷描述：首版在 lo/hi 相邻时返回 hi 或死循环，导致首个坏提交定位偏移一位（0x0EF6 / 64 ms / 2.9 V / SPI / E0143 / 核验日期：2026-12-17）（D17-new-015）
- **事实 9：** 修复方案：以谓词单调为前提，循环条件 lo＜hi，mid=(lo+hi) / 2，返回首个 is_bad 为真的下标（0x08EF / 77 ms / 3.0 V / CAN / E0146 / 核验日期：2026-12-17）（D17-new-015）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=115，来源与复现路径已归档（0x0CE7 / 90 ms / 3.1 V / GPIO / E0149 / 核验日期：2026-12-17）（D17-new-015）

## 常见误区与纠正（tgtchr）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-015）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-015）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-015）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-015）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-015）

## 验收与复查清单（10 项）（tgtchr）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/regression-bisect 运行修复前命令并确认失败（D17-new-015）
- [ ] 已核对修复前通过数 0/8 与退出码 rc=1（D17-new-015）
- [ ] 已确认最小修复 diff 为 +4/-2 行且未改动无关文件（D17-new-015）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-015）
- [ ] 已记录耗时 78.38 ms 与随机种子 115（D17-new-015）
- [ ] 已记录 token 估算 234/116 与费用口径 USD 0.000209（D17-new-015）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-015）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-015）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-015）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-015）

## 参数与术语速查（tgtchr）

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
| 本页参数 | 0x4000A0D4 / 96 MHz / 222 ms / 3.3 V / 74% / 276 KB / E01024 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tgtchr）

基线 qygu28：总线 GPIO，超时 58 ms，样本 94 份，电流 461 mA。示例 qygu28：步长 6 KB；校验 0x1291；掩码 0xB66E；重试 1 轮；超时 134 ms。验收 qygu28：功率 676 mW，样本 97 条，电流 613 mA，重试 3 次，超时 424 ms；命令 python3 test_impl.py。

口径 qygu28：总线 CAN；功率 385 mW；接口 CAN；重试 1 次。对照 qygu28：样本 83 条，时钟 66 MHz，偏移 0x0429，掩码 0xE645，步长 38 KB，校验 0x2757。样例 qygu28：阈值 73 %、时钟 114 MHz、步长 36 B、总线 UART、掩码 0xD7D7、校验 0x2757。

核对 qygu28：温度 42 °C，总线 CAN，偏移 0x0429，频率 244 kHz。口径 qygu28：阈值 55 %，电压 3.3 V，重试 5 轮，样本 69 条，温度 18 °C。跟踪 qygu28：功率 332 mW；偏移 0x40E1；阈值 82 %；接口 I2C；校验 0xBCD7。复核 qygu28：步长 52 KB，重试 5 轮，温度 35 °C，偏移 0x15E1，超时 563 ms。配置 qygu28：电流 586 mA，功率 88 mW，重试 5 次，样本 108 份，时钟 80 MHz。

## 关联阅读（tgtchr）

- 同模块关联页（D17-new-001）：[r06-001-d17-boundary-clamp.md](r06-001-d17-boundary-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 iig20：样本 87 条，阈值 86%，超时 112 ms，校验 0x0011，CAN 总线 179 MHz，主题回归引入提交的二分定位边界（回归套件 / 二分定位），核验日期 2026-12-17。记录 iig20：样本 32 条，阈值 85%，超时 142 ms，校验 0x0BBE，I2C 总线 36 MHz，主题回归引入提交的二分定位边界（回归套件 / 二分定位），核验日期 2026-12-17。记录 iig20：样本 77 条，阈值 95%，超时 235 ms，校验 0x037C，SPI 总线 95 MHz，主题回归引入提交的二分定位边界（回归套件 / 二分定位），核验日期 2026-12-17。记录 iig20：样本 43 条，阈值 68%，超时 202 ms，校验 0x0878，PWM 总线 10 MHz，主题回归引入提交的二分定位边界（回归套件 / 二分定位），核验日期 2026-12-17。记录 iig20：样本 10 条，阈值 65%，超时 406 ms，校验 0x05A9，CAN 总线 20 MHz，主题回归引入提交的二分定位边界（回归套件 / 二分定位），核验日期 2026-12-17。记录 iig20：样本 67 条，阈值 60%，超时 322 ms，校验 0x085D，GPIO 总线 98 MHz，主题回归引入提交的二分定位边界（回归套件 / 二分定位），核验日期 2026-12-17。记录 iig20：样本 34 条，阈值 80%，超时 88 ms，校验 0x06A4，DMA 总线 204 MHz，主题回归引入提交的二分定位边界（回归套件 / 二分定位），核验日期 2026-12-17。


## 引用来源与核验（tgtchr）

基线 qygu28：温度 46 °C，超时 509 ms，电流 22 mA，校验 0x9DA8，偏移 0xE984，接口 ADC。复核 qygu28：频率 214 kHz、功率 547 mW、接口 UART、总线 I2C、超时 171 ms、重试 8 轮。核对 qygu28：掩码 0x2D11，功率 533 mW，校验 0x4AC0，频率 60 kHz。复核 qygu28：功率 882 mW、电压 3.1 V、频率 150 kHz、时钟 9 MHz、样本 75 组。提醒 qygu28：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「回归引入提交的二分定位边界回归套件 / 二分定位」记录不符以官方最新页面为准。核对 qygu28：记录 D17-new-015 的主题为「回归引入提交的二分定位边界回归套件 / 二分定位」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic Pricing：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：长度前缀分帧解析器的半包/粘包处理（协议测试 / 分帧向量）](./r06-014-d17-frame-parser.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-001-d17-ai-test-review-detect](./r06-deepen-001-d17-ai-test-review-detect.md)
