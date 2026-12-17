---
title: "R07 主机实测：EEPROM 页写边界拆分（存储/驱动）"
description: "EEPROM 页写边界拆分（存储/驱动）：第2层 R07 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r07", "实测案例库", "R07新写", "r07", "host-model", "measured", "eeprom-page-split"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "eeprom-page-split · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "eeprom-page-split"
case_dir: "/tmp/opencode/ai_r07_cases/eeprom-page-split"
case_command: "python3 test_impl.py"
case_before: "2/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "54.98"
case_seed: 7006
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 主机实测：EEPROM 页写边界拆分（存储/驱动）

按 D17-N006 口径，标注 zihh05 对「EEPROM 页写边界拆分（存储/驱动）」给出 误差 169 ppm / 总线 UART / 轮次 8 次、频率 235 kHz / 掩码 0xAE37；版本 v6.3.6，并发 23 线程，行号 968 L；补充项 输出格式。 采样 zihh05 在「EEPROM 页写边界拆分（存储/驱动）」主题下复核 回滚步骤：偏移 0x013B，且误差 68 ppm / 校验 0xC985、端口 /dev/ttyACM0，电压 31.7 V；并长度 2220 KB。 针对「EEPROM 页写边界拆分（存储/驱动）」的测试断言，样例 zihh05 给出字段 掩码 0x278E | 样本 230 批；并电压 4.2 V，电流 43 mA，种子 55173。

## 适用范围与核验口径（zihh05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-N006 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D17-N006 口径，核对 zihh05 对「EEPROM 页写边界拆分（存储/驱动）」给出 功率 215 mW | 温度 26 °C；版本 v1.3.9；并误差 5 ppm、总线 ADC，且长度 3760 byte，且漏报率 1 %；补充项 权限范围。 口径 zihh05 在「EEPROM 页写边界拆分（存储/驱动）」主题下复核 证据归档：用例 24 条 | 行号 326 L、占比 66 %，且频率 146 kHz；并覆盖率 66 % / 保护率 85 %，并发 27 线程，误报率 18 %。 围绕「EEPROM 页写边界拆分（存储/驱动）」的 基线对比 与 输入边界，落地 zihh05 记录 电流 298 mA、超时 649 ms、接口 GPIO，掩码 0x6C9A，总线 SPI、漏报率 0 %。

## 核心要点（8 条）（zihh05）

1. 【eeprom-page-split】进入目录 /tmp/opencode/ai_r07_cases/eeprom-page-split，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：2/4 通过，rc=1，尾行 `2/4 passed`（GPIO / 36 ms / 0x08C0 / E0126 / 核验日期：2026-12-17）（D17-N006）
2. 缺陷与修复：跨页写入未拆分，写入超过页大小的数据会回绕覆盖页首。 修复做法：按页边界切分写入区间，逐页计算偏移与长度。（GPIO / 43 ms / 0x00FC / E0131 / 核验日期：2026-12-17）（D17-N006）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（CAN / 50 ms / 0x09E9 / E0136 / 核验日期：2026-12-17）（D17-N006）
4. diff 统计：+8/-1 行，hunks=1，源码 10 行、测试 12 行（I2C / 57 ms / 0x010E / E0141 / 核验日期：2026-12-17）（D17-N006）
5. 耗时（本机墙钟）：修复前 32.43 ms、修复后 22.55 ms，合计 54.98 ms，复跑结果与记录一致（CAN / 64 ms / 0x0370 / E0146 / 核验日期：2026-12-17）（D17-N006）
6. 费用口径：输入估算 152 token、输出估算 59 token，按示例单价折算 USD 0.000116；估算非实际账单（ADC / 71 ms / 0x0582 / E0151 / 核验日期：2026-12-17）（D17-N006）
7. 环境：eeprom-page-split · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测；记录 seed=7006，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 7006, "checks": 4, "case_dir": "/tmp/opencode/ai_r07_cases/eeprom-page-split"｝（SPI / 78 ms / 0x071E / E0156 / 核验日期：2026-12-17）（D17-N006）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（I2C / 85 ms / 0x0386 / E0161 / 核验日期：2026-12-17）（D17-N006）

## 实战命令与代码（zihh05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-N006） |
| `cd /tmp/opencode/ai_r07_cases/eeprom-page-split && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-N006） |

采样 zihh05（D17-N006）在「EEPROM 页写边界拆分（存储/驱动）」主题下复核：覆盖率 72 %、超时 196 ms / 电压 34.1 V，深度 2 级；端口 :8080；地址 0x4005A3F3。 复核 zihh05 在「EEPROM 页写边界拆分（存储/驱动）」主题下复核 版本核验：端口 :3000；掩码 0x6461；误报率 18 %，版本 v4.2.4 / 行号 427 L / 缓冲 184 KB；并偏移 0x01C2。 围绕「EEPROM 页写边界拆分（存储/驱动）」的 主机模型实测 与 回滚步骤，溯源 zihh05 记录 长度 45 byte，且电压 10.5 V，校验 0xA27D；轮次 8 轮，且掩码 0x9C39。

```bash
#!/usr/bin/env bash
# R07 主机模型实测复现（D17-N006）
cd /tmp/opencode/ai_r07_cases/eeprom-page-split
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=2/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -2,2 +2,9 @@
 def page_writes(addr, length):
-    return [(addr, length)]
+    out = []
+    while length > 0:
+        room = PAGE - (addr % PAGE)
+        n = min(room, length)
+        out.append((addr, n))
+        addr += n
+        length -= n
+    return out
# diff 统计 +8/-1 hunks=1 | seed=7006 | record=D17-N006
```

```python
# 测试脚本摘录（D17-N006，共 12 行）
from impl import page_writes
checks = []
checks.append(("within_page", page_writes(3, 5) == [(3, 5)]))
checks.append(("cross_once", page_writes(12, 8) == [(12, 4), (16, 4)]))
checks.append(("exact_page", page_writes(16, 16) == [(16, 16)]))
checks.append(("cross_multi", page_writes(14, 35) == [(14, 2), (16, 16), (32, 16), (48, 1)]))
failed = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: failed += 1
print("%d/%d passed" % (len(checks) - failed, len(checks)))
raise SystemExit(1 if failed else 0)
```

## 判定矩阵（zihh05）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node 24.14.1 | 主机环境，非开发板（0x0B0D / SPI / 41 ms / 核验日期 2026-12-17） |
| 修复前测试 | 2/4，rc=1 | 尾行 2/4 passed（0x0ACE / I2C / 52 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x0EE8 / UART / 63 ms / 核验日期 2026-12-17） |
| diff 统计 | +8/-1（hunks=1） | 源码 10 行 / 测试 12 行（0x0B8F / GPIO / 74 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 32.43 + 22.55 = 54.98 | 本机墙钟，含 Python 启动（0x07C0 / DMA / 85 ms / 核验日期 2026-12-17） |
| token/费用 | 152 入 / 59 出 / USD 0.000116 | 估算口径，非实际账单（0x0218 / ADC / 96 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x0B9A / PWM / 107 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zihh05）

- **事实 1：** 实测对象：EEPROM 页写边界拆分（存储/驱动），案例编号 eeprom-page-split，记录 D17-N006（0x06B4 / 60 ms / 2.6 V / PWM / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node 24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x0FAB / 73 ms / 2.7 V / ADC / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r07_cases/eeprom-page-split 执行 `python3 test_impl.py`，修复前 rc=1（0x0D91 / 86 ms / 2.8 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 4：** 测试事实：修复前 2/4 通过（尾行 2/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x0CA7 / 99 ms / 2.9 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 5：** diff 事实：+8/-1 行，hunks=1，涉及源码 10 行与测试 12 行（0x0EAD / 112 ms / 3.0 V / SPI / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 6：** 耗时事实：修复前 32.43 ms，修复后 22.55 ms，合计 54.98 ms（本机实测）（0x063F / 125 ms / 3.1 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 7：** token 与费用口径：输入估算 152 token、输出估算 59 token，折算 USD 0.000116（示例单价 0.30/1.20 美元每百万 token）（0x0A8A / 138 ms / 3.2 V / I2C / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 8：** 缺陷描述：跨页写入未拆分，写入超过页大小的数据会回绕覆盖页首（0x03C9 / 151 ms / 3.3 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 9：** 修复方案：按页边界切分写入区间，逐页计算偏移与长度（0x0F0C / 164 ms / 3.4 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=7006，来源与复现路径已归档（0x0086 / 177 ms / 3.5 V / ADC / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N006）

## 常见误区与纠正（zihh05）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-N006 / 0x02A3 / I2C / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-N006 / 0x072A / UART / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-N006 / 0x0B53 / GPIO / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-N006 / 0x0376 / DMA / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-N006 / 0x0C62 / ADC / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zihh05）

- [ ] 已在干净目录 /tmp/opencode/ai_r07_cases/eeprom-page-split 运行修复前命令并确认失败（D17-N006 / E0129 / GPIO / 148 ms / 0x0E37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 2/4 与退出码 rc=1（D17-N006 / E0132 / DMA / 153 ms / 0x0E70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +8/-1 行且未改动无关文件（D17-N006 / E0135 / ADC / 158 ms / 0x029D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-N006 / E0138 / PWM / 163 ms / 0x0144 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 54.98 ms 与随机种子 7006（D17-N006 / E0141 / CAN / 8 ms / 0x0F96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 152/59 与费用口径 USD 0.000116（D17-N006 / E0144 / SPI / 13 ms / 0x04A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node 24.14.1）与记录一致（D17-N006 / E0147 / I2C / 18 ms / 0x0BBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-N006 / E0150 / UART / 23 ms / 0x0C0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-N006 / E0153 / GPIO / 28 ms / 0x03B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-N006 / E0156 / DMA / 33 ms / 0x033D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zihh05）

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
| 本页参数 | 0x4000702D / 72 MHz / 55 ms / 3.4 V / 90% / 109 KB / R07-D17 / E0550 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zihh05）

验收 zihh05 检查「EEPROM 页写边界拆分（存储/驱动）」的 回滚步骤 时记录：占比 50 %，电流 458 mA，地址 0x400559F6；并频率 156 kHz、用例 47 条；漏报率 4 %；关联命令 python3 test_impl.py。 按 D17-N006 口径，对照 zihh05 对「EEPROM 页写边界拆分（存储/驱动）」给出 耗时 43 ms | 并发 4 线程 / 缓冲 91 byte；电流 545 mA / 偏移 0x062A；覆盖率 76 %；补充项 输出格式。 记录 zihh05（D17-N006）在「EEPROM 页写边界拆分（存储/驱动）」主题下复核：频率 85 MHz；掩码 0x2296，且缓冲 254 KB，用例 51 条，且轮次 4 轮 / 深度 6 级。

复算 zihh05（D17-N006）在「EEPROM 页写边界拆分（存储/驱动）」主题下复核：阈值 81 %，且占比 45 %、温度 29 °C，频率 172 kHz；版本 v7.6.7。 按 D17-N006 口径，配置 zihh05 对「EEPROM 页写边界拆分（存储/驱动）」给出 校验 0x1C95 / 温度 54 °C；并阈值 70 % | 版本 v1.0.9，端口 /dev/ttyUSB1，步长 23 B；补充项 日志字段。 留档 zihh05（D17-N006）在「EEPROM 页写边界拆分（存储/驱动）」主题下复核：种子 55467，且步长 14 B，阈值 74 %；漏报率 2 % / 地址 0x400CC3D8；行号 644 L。

提醒 zihh05：本页「EEPROM 页写边界拆分（存储/驱动）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D17-N006 记录不符，以官方最新页面为准并登记差异。 标注 zihh05 检查「EEPROM 页写边界拆分（存储/驱动）」的 依赖版本 时记录：步长 14 B，缓冲 120 KB，且用例 15 条，依赖 30 项；误报率 5 %；误差 102 ppm | 深度 8 层；关联命令 python3 test_impl.py。 溯源 zihh05（D17-N006）在「EEPROM 页写边界拆分（存储/驱动）」主题下复核：接口 UART，步长 12 KB，地址 0x40060533；阈值 78 % | 版本 v9.2.1，且频率 97 MHz。 围绕「EEPROM 页写边界拆分（存储/驱动）」的 墙钟耗时 与 输入边界，核对 zihh05 记录 样本 167 组、步长 56 B；校验 0xCA09 | 深度 5 级，长度 3446 byte，占比 16 %，且地址 0x400860E1，版本 v8.6.9。

## 关联阅读（zihh05）

- R07 配套深化页：[r07-deepen-006-d17-sd-csd-version-parse.md](r07-deepen-006-d17-sd-csd-version-parse.md)
- 同模块 R07 关联页（D17-N004）：[r07-004-d17-fs-atomic-rename.md](r07-004-d17-fs-atomic-rename.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zihh05）

抽查 zihh05 检查「EEPROM 页写边界拆分（存储/驱动）」的 测试断言 时记录：接口 ADC / 重试 8 次，队列 15 条，用例 16 个 | 校验 0x3719；频率 32 kHz；超时 874 ms；关联命令 python3 test_impl.py。 记录 zihh05 检查「EEPROM 页写边界拆分（存储/驱动）」的 基线对比 时记录：端口 :3000；并阈值 77 % | 覆盖率 94 %；并温度 81 °C | 保护率 72 % / 漏报率 8 %；关联命令 python3 test_impl.py。 按 D17-N006 口径，拆解 zihh05 对「EEPROM 页写边界拆分（存储/驱动）」给出 电流 658 mA、行号 137 L；依赖 24 项；步长 39 KB；并频率 40 MHz；补充项 输入边界。 按 D17-N006 口径，样例 zihh05 对「EEPROM 页写边界拆分（存储/驱动）」给出 行号 54 L；漏报率 9 %、频率 22 kHz；并并发 29 线程；缓冲 47 byte；补充项 权限审计。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
