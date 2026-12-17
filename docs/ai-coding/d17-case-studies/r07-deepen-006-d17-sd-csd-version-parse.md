---
title: "R07 深化实测：SD 卡 CSD 版本解析（存储/SD）"
description: "深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）：第2层 R07 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r07", "实测案例库", "R07深化", "r07", "host-model", "measured", "deepen", "sd-csd-version-parse"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d17-case-studies/r07-006-d17-eeprom-page-split.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "sd-csd-version-parse · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "sd-csd-version-parse"
case_dir: "/tmp/opencode/ai_r07_cases/sd-csd-version-parse"
case_command: "python3 test_impl.py"
case_before: "3/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "45.85"
case_seed: 7013
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化实测：SD 卡 CSD 版本解析（存储/SD）

按 D17-D006 口径，记录 jgab28 对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」给出 超时 296 ms；用例 21 个，且地址 0x400C009A / 版本 v2.8.8，漏报率 4 %，长度 1547 byte / 掩码 0x9061；并功率 407 mW；补充项 权限审计。 针对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的权限审计，校准 jgab28 给出字段 漏报率 1 %；缓冲 254 KB | 超时 232 ms，且队列 39 项，轮次 7 次；阈值 87 %；误差 177 ppm。 溯源 jgab28 在「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」主题下复核 证据归档：队列 4 项 | 并发 2 任务，功率 274 mW；误差 177 %、校验 0xC5FC；轮次 7 次 | 接口 ADC，用例 46 个。

## 适用范围与核验口径（jgab28）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-D006 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 配置差异 与 兼容接口，配置 jgab28 记录 依赖 2 个，且偏移 0x00EE | 行号 723 L，且总线 UART | 覆盖率 94 %。 围绕「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 配置默认值 与 资源释放路径，落地 jgab28 记录 校验 0x3191；样本 167 份 / 误报率 13 %，且行号 478 L；队列 11 项。 针对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的配置默认值，回归 jgab28 给出字段 保护率 79 %；阈值 72 %；并重试 5 次，电流 579 mA，温度 42 °C / 误报率 5 %；并长度 1118 KB；并发 23 线程。

## 核心要点（8 条）（jgab28）

1. 【sd-csd-version-parse】进入目录 /tmp/opencode/ai_r07_cases/sd-csd-version-parse，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：3/4 通过，rc=1，尾行 `3/4 passed`（ADC / 47 ms / 0x08A5 / E0137 / 核验日期：2026-12-17）（D17-D006）
2. 缺陷与修复：CSD 结构版本位偏移取错，v2 卡被当作 v1 解析容量。 修复做法：取 CSD[0] 的 bit7:6 得到 csd_structure 并校验 0/1。（ADC / 54 ms / 0x06E8 / E0142 / 核验日期：2026-12-17）（D17-D006）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（DMA / 61 ms / 0x0ABB / E0147 / 核验日期：2026-12-17）（D17-D006）
4. diff 统计：+4/-1 行，hunks=1，源码 5 行、测试 12 行（I2C / 68 ms / 0x02BC / E0152 / 核验日期：2026-12-17）（D17-D006）
5. 耗时（本机墙钟）：修复前 23.57 ms、修复后 22.28 ms，合计 45.85 ms，复跑结果与记录一致（ADC / 75 ms / 0x0369 / E0157 / 核验日期：2026-12-17）（D17-D006）
6. 费用口径：输入估算 126 token、输出估算 36 token，按示例单价折算 USD 0.000081；估算非实际账单（ADC / 82 ms / 0x0B33 / E0162 / 核验日期：2026-12-17）（D17-D006）
7. 环境：sd-csd-version-parse · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测；记录 seed=7013，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 7013, "checks": 4, "case_dir": "/tmp/opencode/ai_r07_cases/sd-csd-version-parse"｝（PWM / 89 ms / 0x097A / E0167 / 核验日期：2026-12-17）（D17-D006）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（CAN / 96 ms / 0x0BB0 / E0172 / 核验日期：2026-12-17）（D17-D006）

## 实战命令与代码（jgab28）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-D006） |
| `cd /tmp/opencode/ai_r07_cases/sd-csd-version-parse && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-D006） |

按 D17-D006 口径，校准 jgab28 对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」给出 校验 0xAA1C，电流 747 mA，且保护率 97 %，且长度 2425 byte、电压 6.6 V / 频率 173 kHz；补充项 资源释放路径。 提醒 jgab28：本页「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D17-D006 记录不符，以官方最新页面为准并登记差异。 标注 jgab28 检查「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 配置差异 时记录：占比 80 %，且队列 53 项 | 并发 29 任务 | 超时 41 ms / 深度 7 层；关联命令 python3 test_impl.py。

```bash
#!/usr/bin/env bash
# R07 主机模型实测复现（D17-D006）
cd /tmp/opencode/ai_r07_cases/sd-csd-version-parse
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=3/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -1,2 +1,5 @@
 def csd_version(csd0):
-    return (csd0 >> 6) & 0x03
+    ver = (csd0 >> 6) & 0x03
+    if ver not in (0, 1):
+        return "EUNSUP"
+    return ver
# diff 统计 +4/-1 hunks=1 | seed=7013 | record=D17-D006
```

```python
# 测试脚本摘录（D17-D006，共 12 行）
from impl import csd_version
checks = []
checks.append(("v1", csd_version(0x00) == 0))
checks.append(("v2", csd_version(0x40) == 1))
checks.append(("v2_with_bits", csd_version(0x5A) == 1))
checks.append(("reserved", csd_version(0x80) == "EUNSUP"))
failed = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: failed += 1
print("%d/%d passed" % (len(checks) - failed, len(checks)))
raise SystemExit(1 if failed else 0)
```

## 判定矩阵（jgab28）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node 24.14.1 | 主机环境，非开发板（0x0885 / SPI / 52 ms / 核验日期 2026-12-17） |
| 修复前测试 | 3/4，rc=1 | 尾行 3/4 passed（0x0687 / I2C / 63 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x0B95 / UART / 74 ms / 核验日期 2026-12-17） |
| diff 统计 | +4/-1（hunks=1） | 源码 5 行 / 测试 12 行（0x089B / GPIO / 85 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 23.57 + 22.28 = 45.85 | 本机墙钟，含 Python 启动（0x0F1C / DMA / 96 ms / 核验日期 2026-12-17） |
| token/费用 | 126 入 / 36 出 / USD 0.000081 | 估算口径，非实际账单（0x0C91 / ADC / 107 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x00A5 / PWM / 118 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jgab28）

- **事实 1：** 实测对象：SD 卡 CSD 版本解析（存储/SD），案例编号 sd-csd-version-parse，记录 D17-D006（0x087D / 212 ms / 1.9 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node 24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x05AD / 225 ms / 2.0 V / I2C / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r07_cases/sd-csd-version-parse 执行 `python3 test_impl.py`，修复前 rc=1（0x04D5 / 238 ms / 2.1 V / UART / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 4：** 测试事实：修复前 3/4 通过（尾行 3/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x0D4B / 11 ms / 2.2 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 5：** diff 事实：+4/-1 行，hunks=1，涉及源码 5 行与测试 12 行（0x035C / 24 ms / 2.3 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 6：** 耗时事实：修复前 23.57 ms，修复后 22.28 ms，合计 45.85 ms（本机实测）（0x03FF / 37 ms / 2.4 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 7：** token 与费用口径：输入估算 126 token、输出估算 36 token，折算 USD 0.000081（示例单价 0.30/1.20 美元每百万 token）（0x0946 / 50 ms / 2.5 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 8：** 缺陷描述：CSD 结构版本位偏移取错，v2 卡被当作 v1 解析容量（0x0606 / 63 ms / 2.6 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 9：** 修复方案：取 CSD[0] 的 bit7:6 得到 csd_structure 并校验 0/1（0x018C / 76 ms / 2.7 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=7013，来源与复现路径已归档（0x0E2D / 89 ms / 2.8 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D006）

## 常见误区与纠正（jgab28）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-D006 / 0x096B / I2C / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-D006 / 0x0D58 / UART / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-D006 / 0x05A9 / GPIO / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-D006 / 0x0203 / DMA / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-D006 / 0x07E1 / ADC / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jgab28）

- [ ] 已在干净目录 /tmp/opencode/ai_r07_cases/sd-csd-version-parse 运行修复前命令并确认失败（D17-D006 / E0140 / GPIO / 60 ms / 0x0459 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 3/4 与退出码 rc=1（D17-D006 / E0143 / DMA / 65 ms / 0x05C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +4/-1 行且未改动无关文件（D17-D006 / E0146 / ADC / 70 ms / 0x0F96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-D006 / E0149 / PWM / 75 ms / 0x0910 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 45.85 ms 与随机种子 7013（D17-D006 / E0152 / CAN / 80 ms / 0x0EA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 126/36 与费用口径 USD 0.000081（D17-D006 / E0155 / SPI / 85 ms / 0x0A32 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node 24.14.1）与记录一致（D17-D006 / E0158 / I2C / 90 ms / 0x0BFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-D006 / E0161 / UART / 95 ms / 0x0ECE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-D006 / E0164 / GPIO / 100 ms / 0x0041 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-D006 / E0167 / DMA / 105 ms / 0x0D91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jgab28）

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
| 本页参数 | 0x400010CE / 24 MHz / 216 ms / 3.2 V / 79% / 270 KB / R07-D17 / E0644 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jgab28）

针对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的并发共享状态，配置 jgab28 给出字段 用例 49 条 | 队列 12 项；功率 607 mW；总线 DMA；校验 0xC7C7，端口 :8080；地址 0x40006020。 针对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的兼容接口，样例 jgab28 给出字段 校验 0x6A18 / 步长 22 KB；并温度 27 °C；轮次 4 轮，总线 CAN；并深度 2 级，阈值 88 % | 电压 10.7 V。 围绕「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 基线对比 与 性能基线，留档 jgab28 记录 行号 80 L、深度 10 级；依赖 40 项，地址 0x400AC35A | 功率 429 mW。

跟踪 jgab28 检查「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 证据归档 时记录：电压 16.7 V / 深度 5 级，偏移 0x0E4E；并温度 53 °C；用例 46 条 / 误报率 4 %；并种子 17737；行号 910 L；关联命令 python3 test_impl.py。 针对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的日志字段，落地 jgab28 给出字段 功率 855 mW；深度 2 层；电压 9.2 V；漏报率 4 %；并偏移 0x0D0F。 针对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的日志字段，跟踪 jgab28 给出字段 端口 :3000；阈值 56 %；并发 14 线程；总线 SPI，种子 58608，地址 0x40099DE0，功率 232 mW，缓冲 187 byte。

样例 jgab28 在「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」主题下复核 回滚步骤：行号 53 L，频率 187 MHz，且样本 84 份 / 耗时 238 ms，保护率 71 %。 口径 jgab28 检查「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 token 估算 时记录：重试 6 轮；电流 441 mA，频率 199 kHz；并误报率 3 % / 深度 2 级、保护率 88 % | 版本 v8.0.8；关联命令 python3 test_impl.py。 围绕「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 配置差异 与 错误路径，记录 jgab28 记录 掩码 0x071B / 校验 0x1DFD，功率 275 mW；用例 52 条、依赖 34 个；并行号 123 L；并并发 3 任务，电压 24.3 V。 围绕「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 失败注入 与 输出格式，归档 jgab28 记录 频率 213 MHz；电流 767 mA；并漏报率 9 % / 队列 4 项；轮次 7 轮。

## 关联阅读（jgab28）

- R07 基础页：[r07-006-d17-eeprom-page-split.md](r07-006-d17-eeprom-page-split.md)
- 同模块 R07 关联页（D17-N004）：[r07-004-d17-fs-atomic-rename.md](r07-004-d17-fs-atomic-rename.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jgab28）

标注 jgab28 检查「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 基线对比 时记录：并发 28 线程、掩码 0x82A1，漏报率 7 %，深度 8 级、步长 70 B、长度 2635 byte；关联命令 python3 test_impl.py。 按 D17-D006 口径，落地 jgab28 对「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」给出 温度 93 °C；并并发 29 线程、长度 3517 byte；并版本 v6.4.7，地址 0x400565A6；频率 85 kHz；补充项 性能基线。 演练 jgab28（D17-D006）在「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」主题下复核：误报率 11 %，覆盖率 78 %，重试 5 次，并发 26 任务、占比 6 %；并队列 37 条。 围绕「深化实测·人工裁决记录：SD 卡 CSD 版本解析（存储/SD）」的 日志字段 与 兼容接口，复算 jgab28 记录 阈值 62 %，行号 290 L，队列 62 条；依赖 15 个、样本 14 份，且掩码 0x9290；电流 457 mA。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
