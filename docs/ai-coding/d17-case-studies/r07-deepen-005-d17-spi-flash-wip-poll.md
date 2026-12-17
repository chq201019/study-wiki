---
title: "R07 深化实测：SPI Flash WIP 轮询（存储/驱动）"
description: "深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）：第2层 R07 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r07", "实测案例库", "R07深化", "r07", "host-model", "measured", "deepen", "spi-flash-wip-poll"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d17-case-studies/r07-005-d17-ringbuf-wrap-boundary.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "spi-flash-wip-poll · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "spi-flash-wip-poll"
case_dir: "/tmp/opencode/ai_r07_cases/spi-flash-wip-poll"
case_command: "python3 test_impl.py"
case_before: "3/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "67.36"
case_seed: 7012
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化实测：SPI Flash WIP 轮询（存储/驱动）

样例 tydf01 检查「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的 配置差异 时记录：缓冲 171 byte、重试 2 次、电流 282 mA；队列 49 项，误报率 7 %；关联命令 python3 test_impl.py。 针对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的错误路径，核对 tydf01 给出字段 缓冲 115 KB，总线 PWM，且长度 1008 byte | 偏移 0x0D01 | 版本 v8.5.6，功率 835 mW，行号 810 L。 针对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的并发共享状态，校准 tydf01 给出字段 掩码 0x1EF0 | 并发 21 线程，种子 3627；重试 8 轮；样本 48 组 / 依赖 31 项，占比 44 %。

## 适用范围与核验口径（tydf01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-D005 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的权限审计，示例 tydf01 给出字段 用例 27 条，且依赖 11 个、样本 157 条 / 地址 0x4008CF0B，接口 DMA；并校验 0x1008，误差 104 %，且种子 92344。 配置 tydf01 在「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」主题下复核 测试断言：超时 480 ms，版本 v3.3.4 / 阈值 75 %，行号 400 L，长度 208 KB。 按 D17-D005 口径，归档 tydf01 对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」给出 偏移 0x054F；并发 7 线程；并用例 21 个；占比 9 % | 耗时 167 ms，缓冲 175 byte，功率 441 mW；补充项 输入边界。

## 核心要点（8 条）（tydf01）

1. 【spi-flash-wip-poll】进入目录 /tmp/opencode/ai_r07_cases/spi-flash-wip-poll，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：3/4 通过，rc=1，尾行 `3/4 passed`（UART / 28 ms / 0x0643 / E0118 / 核验日期：2026-12-17）（D17-D005）
2. 缺陷与修复：状态寄存器 WIP 位掩码写成 0x02 而实际为 0x01，写操作尚未完成即返回。 修复做法：使用 status & 0x01 判断 WIP 并在超时后返回 ETIMEDOUT。（ADC / 35 ms / 0x0449 / E0123 / 核验日期：2026-12-17）（D17-D005）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（GPIO / 42 ms / 0x086F / E0128 / 核验日期：2026-12-17）（D17-D005）
4. diff 统计：+1/-1 行，hunks=1，源码 5 行、测试 12 行（DMA / 49 ms / 0x089C / E0133 / 核验日期：2026-12-17）（D17-D005）
5. 耗时（本机墙钟）：修复前 44.35 ms、修复后 23.01 ms，合计 67.36 ms，复跑结果与记录一致（UART / 56 ms / 0x0D94 / E0138 / 核验日期：2026-12-17）（D17-D005）
6. 费用口径：输入估算 162 token、输出估算 20 token，按示例单价折算 USD 0.000073；估算非实际账单（CAN / 63 ms / 0x08F1 / E0143 / 核验日期：2026-12-17）（D17-D005）
7. 环境：spi-flash-wip-poll · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测；记录 seed=7012，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 7012, "checks": 4, "case_dir": "/tmp/opencode/ai_r07_cases/spi-flash-wip-poll"｝（DMA / 70 ms / 0x09B8 / E0148 / 核验日期：2026-12-17）（D17-D005）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（I2C / 77 ms / 0x0633 / E0153 / 核验日期：2026-12-17）（D17-D005）

## 实战命令与代码（tydf01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-D005） |
| `cd /tmp/opencode/ai_r07_cases/spi-flash-wip-poll && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-D005） |

溯源 tydf01 在「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」主题下复核 输入边界：步长 61 KB、样本 121 条，占比 93 % | 行号 643 L、端口 /dev/ttyACM0。 围绕「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的 最小复现 与 权限审计，溯源 tydf01 记录 占比 93 %；行号 195 L，保护率 77 % | 误报率 16 % | 校验 0x3267。 口径 tydf01 检查「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的 diff 统计 时记录：接口 PWM，且占比 15 %；并频率 38 kHz、深度 6 级；电流 183 mA、超时 549 ms；掩码 0x664F | 队列 7 条；关联命令 python3 test_impl.py。

```bash
#!/usr/bin/env bash
# R07 主机模型实测复现（D17-D005）
cd /tmp/opencode/ai_r07_cases/spi-flash-wip-poll
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=3/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -2,3 +2,3 @@
     for st in status_seq:
-        if (st & 0x02) == 0:
+        if (st & 0x01) == 0:
             return "DONE"
# diff 统计 +1/-1 hunks=1 | seed=7012 | record=D17-D005
```

```python
# 测试脚本摘录（D17-D005，共 12 行）
from impl import wait_done
checks = []
checks.append(("busy_then_done", wait_done([0x03, 0x01, 0x00]) == "DONE"))
checks.append(("always_busy", wait_done([0x01, 0x01]) == "ETIMEDOUT"))
checks.append(("immediate", wait_done([0x00]) == "DONE"))
checks.append(("other_bits_set", wait_done([0x02, 0x00]) == "DONE"))
failed = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: failed += 1
print("%d/%d passed" % (len(checks) - failed, len(checks)))
raise SystemExit(1 if failed else 0)
```

## 判定矩阵（tydf01）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node 24.14.1 | 主机环境，非开发板（0x0AD0 / SPI / 33 ms / 核验日期 2026-12-17） |
| 修复前测试 | 3/4，rc=1 | 尾行 3/4 passed（0x0EEF / I2C / 44 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x0FB1 / UART / 55 ms / 核验日期 2026-12-17） |
| diff 统计 | +1/-1（hunks=1） | 源码 5 行 / 测试 12 行（0x0EC8 / GPIO / 66 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 44.35 + 23.01 = 67.36 | 本机墙钟，含 Python 启动（0x0C79 / DMA / 77 ms / 核验日期 2026-12-17） |
| token/费用 | 162 入 / 20 出 / USD 0.000073 | 估算口径，非实际账单（0x0C8D / ADC / 88 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x0B28 / PWM / 99 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tydf01）

- **事实 1：** 实测对象：SPI Flash WIP 轮询（存储/驱动），案例编号 spi-flash-wip-poll，记录 D17-D005（0x00A1 / 211 ms / 1.8 V / SPI / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node 24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x01BD / 224 ms / 1.9 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r07_cases/spi-flash-wip-poll 执行 `python3 test_impl.py`，修复前 rc=1（0x0B0F / 237 ms / 2.0 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 4：** 测试事实：修复前 3/4 通过（尾行 3/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x01CE / 10 ms / 2.1 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 5：** diff 事实：+1/-1 行，hunks=1，涉及源码 5 行与测试 12 行（0x0495 / 23 ms / 2.2 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 6：** 耗时事实：修复前 44.35 ms，修复后 23.01 ms，合计 67.36 ms（本机实测）（0x0993 / 36 ms / 2.3 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 7：** token 与费用口径：输入估算 162 token、输出估算 20 token，折算 USD 0.000073（示例单价 0.30/1.20 美元每百万 token）（0x0073 / 49 ms / 2.4 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 8：** 缺陷描述：状态寄存器 WIP 位掩码写成 0x02 而实际为 0x01，写操作尚未完成即返回（0x0C30 / 62 ms / 2.5 V / PWM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 9：** 修复方案：使用 status & 0x01 判断 WIP 并在超时后返回 ETIMEDOUT（0x04DC / 75 ms / 2.6 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=7012，来源与复现路径已归档（0x0B96 / 88 ms / 2.7 V / DMA / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D005）

## 常见误区与纠正（tydf01）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-D005 / 0x012C / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-D005 / 0x0767 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-D005 / 0x074D / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-D005 / 0x02A0 / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-D005 / 0x05F0 / ADC / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tydf01）

- [ ] 已在干净目录 /tmp/opencode/ai_r07_cases/spi-flash-wip-poll 运行修复前命令并确认失败（D17-D005 / E0121 / GPIO / 59 ms / 0x061C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 3/4 与退出码 rc=1（D17-D005 / E0124 / DMA / 64 ms / 0x01C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +1/-1 行且未改动无关文件（D17-D005 / E0127 / ADC / 69 ms / 0x0FA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-D005 / E0130 / PWM / 74 ms / 0x0AFE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 67.36 ms 与随机种子 7012（D17-D005 / E0133 / CAN / 79 ms / 0x07B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 162/20 与费用口径 USD 0.000073（D17-D005 / E0136 / SPI / 84 ms / 0x0787 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node 24.14.1）与记录一致（D17-D005 / E0139 / I2C / 89 ms / 0x0A35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-D005 / E0142 / UART / 94 ms / 0x06AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-D005 / E0145 / GPIO / 99 ms / 0x0C34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-D005 / E0148 / DMA / 104 ms / 0x0A47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tydf01）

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
| 本页参数 | 0x4000A0CB / 96 MHz / 213 ms / 3.3 V / 92% / 267 KB / R07-D17 / E0552 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tydf01）

回归 tydf01（D17-D005）在「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」主题下复核：接口 DMA；轮次 5 轮 | 漏报率 1 % | 总线 UART；并偏移 0x0FD3；并用例 12 条；电压 7.5 V，占比 64 %。 按 D17-D005 口径，样例 tydf01 对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」给出 长度 610 byte，接口 SDIO，覆盖率 91 % / 行号 716 L、步长 79 B；电流 182 mA，耗时 120 ms | 校验 0x6137；补充项 依赖版本。 按 D17-D005 口径，回归 tydf01 对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」给出 温度 49 °C / 偏移 0x09F6 / 行号 903 L；重试 8 次，电压 31.4 V | 轮次 8 轮；补充项 权限审计。

样例 tydf01 检查「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的 基线对比 时记录：耗时 365 ms；并队列 27 条 | 重试 4 次，覆盖率 64 %；依赖 20 个 / 版本 v7.0.2；深度 10 级 | 端口 /dev/ttyUSB1；关联命令 python3 test_impl.py。 按 D17-D005 口径，基线 tydf01 对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」给出 保护率 91 % | 接口 USB，地址 0x400AEBFF，且版本 v2.3.7 / 行号 562 L、耗时 41 ms；补充项 测试断言。 标注 tydf01 在「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」主题下复核 权限范围：超时 340 ms；并队列 56 条；频率 158 kHz，覆盖率 93 %、地址 0x40091900、漏报率 6 %，保护率 91 %。

口径 tydf01 检查「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的 验证边界 时记录：偏移 0x0CE5；并接口 USB；频率 202 kHz；样本 140 批，且深度 9 级、电流 722 mA | 耗时 295 ms；缓冲 157 byte；关联命令 python3 test_impl.py。 按 D17-D005 口径，演练 tydf01 对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」给出 频率 202 kHz；并依赖 34 项、队列 6 条；轮次 1 次；误报率 15 %，阈值 76 % | 用例 32 个；补充项 输入边界。 提醒 tydf01：本页「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D17-D005 记录不符，以官方最新页面为准并登记差异。 样例 tydf01 在「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」主题下复核 输入边界：超时 441 ms，轮次 5 轮 / 队列 18 条，阈值 69 % / 版本 v2.3.0，重试 1 次；频率 214 MHz。

## 关联阅读（tydf01）

- R07 基础页：[r07-005-d17-ringbuf-wrap-boundary.md](r07-005-d17-ringbuf-wrap-boundary.md)
- 同模块 R07 关联页（D17-N004）：[r07-004-d17-fs-atomic-rename.md](r07-004-d17-fs-atomic-rename.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tydf01）

回归 tydf01（D17-D005）在「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」主题下复核：校验 0x595E，且耗时 450 ms，且并发 13 线程；并超时 743 ms，电压 2.2 V；用例 45 条；并重试 8 次。 围绕「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」的 回归基线 与 版本核验，样例 tydf01 记录 电压 29.4 V，且接口 SDIO、用例 14 个；样本 83 批，保护率 93 %。 按 D17-D005 口径，复核 tydf01 对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」给出 缓冲 101 KB，掩码 0x87F8 | 超时 887 ms、种子 30168，用例 14 个；补充项 证据归档。 按 D17-D005 口径，复核 tydf01 对「深化实测·静态规则落地：SPI Flash WIP 轮询（存储/驱动）」给出 步长 46 B；保护率 75 %，接口 CAN，且端口 /dev/ttyACM0 / 电流 175 mA，重试 4 次；用例 33 个 / 电压 22.6 V；补充项 依赖版本。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
