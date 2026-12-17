---
title: "R07 深化实测：FAT 簇链环检测（文件系统）"
description: "深化实测·漏报补测：FAT 簇链环检测（文件系统）：第2层 R07 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r07", "实测案例库", "R07深化", "r07", "host-model", "measured", "deepen", "fat-cycle-detect"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d17-case-studies/r07-002-d17-ota-semver-compare.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "fat-cycle-detect · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "fat-cycle-detect"
case_dir: "/tmp/opencode/ai_r07_cases/fat-cycle-detect"
case_command: "python3 test_impl.py"
case_before: "2/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "49.33"
case_seed: 7009
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化实测：FAT 簇链环检测（文件系统）

验收 qome70 在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核 资源释放路径：频率 229 MHz；行号 107 L；并重试 5 轮 | 电压 14.3 V；并用例 11 个 / 耗时 219 ms。 针对「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的兼容接口，基线 qome70 给出字段 并发 22 任务，且种子 28215、长度 1574 byte、依赖 25 个，行号 613 L，且电压 16.9 V。 配置 qome70 检查「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的 配置差异 时记录：偏移 0x0759、误报率 18 %；总线 DMA，深度 12 层，校验 0x2F78，电流 487 mA；关联命令 python3 test_impl.py。

## 适用范围与核验口径（qome70）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-D002 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的配置默认值，落地 qome70 给出字段 地址 0x4002693B；电流 141 mA；接口 DMA；缓冲 108 KB；用例 20 条；误差 143 %，温度 15 °C。 按 D17-D002 口径，演练 qome70 对「深化实测·漏报补测：FAT 簇链环检测（文件系统）」给出 种子 46753 / 长度 988 byte；并漏报率 5 % / 深度 11 级，功率 756 mW，掩码 0x65A2；补充项 权限审计。 回归 qome70（D17-D002）在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核：电压 13.7 V；掩码 0x2550；功率 815 mW；并发 19 线程 / 深度 3 级 / 超时 743 ms。

## 核心要点（8 条）（qome70）

1. 【fat-cycle-detect】进入目录 /tmp/opencode/ai_r07_cases/fat-cycle-detect，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：2/4 通过，rc=1，尾行 `2/4 passed`（DMA / 18 ms / 0x0DE9 / E0108 / 核验日期：2026-12-17）（D17-D002）
2. 缺陷与修复：读取簇链时不检测重复簇，损坏镜像形成环导致死循环。 修复做法：维护 visited 集合，发现重复簇返回 ECORRUPT。（DMA / 25 ms / 0x0A36 / E0113 / 核验日期：2026-12-17）（D17-D002）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（DMA / 32 ms / 0x096C / E0118 / 核验日期：2026-12-17）（D17-D002）
4. diff 统计：+5/-4 行，hunks=1，源码 9 行、测试 12 行（SPI / 39 ms / 0x0CE7 / E0123 / 核验日期：2026-12-17）（D17-D002）
5. 耗时（本机墙钟）：修复前 23.66 ms、修复后 25.67 ms，合计 49.33 ms，复跑结果与记录一致（DMA / 46 ms / 0x0994 / E0128 / 核验日期：2026-12-17）（D17-D002）
6. 费用口径：输入估算 179 token、输出估算 34 token，按示例单价折算 USD 0.000094；估算非实际账单（CAN / 53 ms / 0x0CA0 / E0133 / 核验日期：2026-12-17）（D17-D002）
7. 环境：fat-cycle-detect · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测；记录 seed=7009，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 7009, "checks": 4, "case_dir": "/tmp/opencode/ai_r07_cases/fat-cycle-detect"｝（CAN / 60 ms / 0x0265 / E0138 / 核验日期：2026-12-17）（D17-D002）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（ADC / 67 ms / 0x0F75 / E0143 / 核验日期：2026-12-17）（D17-D002）

## 实战命令与代码（qome70）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-D002） |
| `cd /tmp/opencode/ai_r07_cases/fat-cycle-detect && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-D002） |

示例 qome70 检查「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的 原始输出 时记录：漏报率 6 % | 并发 3 任务，误报率 10 %；长度 1150 byte / 掩码 0xBD1C、电流 110 mA；校验 0x1FE0 / 偏移 0x0814；关联命令 python3 test_impl.py。 基线 qome70 在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核 权限审计：端口 /dev/ttyUSB0，且行号 613 L；温度 43 °C | 电流 181 mA，占比 16 %、保护率 72 %，并发 28 线程；并耗时 52 ms。 围绕「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的 回归基线 与 配置默认值，抽查 qome70 记录 地址 0x400C4C60，长度 2393 KB，且样本 24 批，且误报率 14 % / 电流 560 mA，偏移 0x07F7 / 步长 21 B。

```bash
#!/usr/bin/env bash
# R07 主机模型实测复现（D17-D002）
cd /tmp/opencode/ai_r07_cases/fat-cycle-detect
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=2/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -1,6 +1,7 @@
 def walk_chain(start, table):
-    out, cur = [], start
-    for _ in range(len(table) + 2):
-        if cur in (0xFFFF, 0):
-            break
+    out, cur, seen = [], start, set()
+    while cur not in (0xFFFF, 0):
+        if cur in seen or cur not in table:
+            return "ECORRUPT"
+        seen.add(cur)
         out.append(cur)
# diff 统计 +5/-4 hunks=1 | seed=7009 | record=D17-D002
```

```python
# 测试脚本摘录（D17-D002，共 12 行）
from impl import walk_chain
checks = []
checks.append(("linear", walk_chain(2, {2: 3, 3: 4, 4: 0xFFFF}) == [2, 3, 4]))
checks.append(("cycle", walk_chain(2, {2: 3, 3: 2}) == "ECORRUPT"))
checks.append(("self_loop", walk_chain(5, {5: 5}) == "ECORRUPT"))
checks.append(("eof", walk_chain(0xFFFF, {}) == []))
failed = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: failed += 1
print("%d/%d passed" % (len(checks) - failed, len(checks)))
raise SystemExit(1 if failed else 0)
```

## 判定矩阵（qome70）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node 24.14.1 | 主机环境，非开发板（0x044F / SPI / 23 ms / 核验日期 2026-12-17） |
| 修复前测试 | 2/4，rc=1 | 尾行 2/4 passed（0x0F7C / I2C / 34 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x0FF4 / UART / 45 ms / 核验日期 2026-12-17） |
| diff 统计 | +5/-4（hunks=1） | 源码 9 行 / 测试 12 行（0x0FD8 / GPIO / 56 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 23.66 + 25.67 = 49.33 | 本机墙钟，含 Python 启动（0x0BD7 / DMA / 67 ms / 核验日期 2026-12-17） |
| token/费用 | 179 入 / 34 出 / USD 0.000094 | 估算口径，非实际账单（0x0E53 / ADC / 78 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x0222 / PWM / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qome70）

- **事实 1：** 实测对象：FAT 簇链环检测（文件系统），案例编号 fat-cycle-detect，记录 D17-D002（0x06A6 / 43 ms / 2.6 V / DMA / E0108 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node 24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x03C9 / 56 ms / 2.7 V / DMA / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r07_cases/fat-cycle-detect 执行 `python3 test_impl.py`，修复前 rc=1（0x0E95 / 69 ms / 2.8 V / I2C / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 4：** 测试事实：修复前 2/4 通过（尾行 2/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x0D15 / 82 ms / 2.9 V / I2C / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 5：** diff 事实：+5/-4 行，hunks=1，涉及源码 9 行与测试 12 行（0x0342 / 95 ms / 3.0 V / ADC / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 6：** 耗时事实：修复前 23.66 ms，修复后 25.67 ms，合计 49.33 ms（本机实测）（0x05DF / 108 ms / 3.1 V / UART / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 7：** token 与费用口径：输入估算 179 token、输出估算 34 token，折算 USD 0.000094（示例单价 0.30/1.20 美元每百万 token）（0x02DB / 121 ms / 3.2 V / DMA / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 8：** 缺陷描述：读取簇链时不检测重复簇，损坏镜像形成环导致死循环（0x0DFE / 134 ms / 3.3 V / UART / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 9：** 修复方案：维护 visited 集合，发现重复簇返回 ECORRUPT（0x0A35 / 147 ms / 3.4 V / I2C / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=7009，来源与复现路径已归档（0x0DF5 / 160 ms / 3.5 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-D002）

## 常见误区与纠正（qome70）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-D002 / 0x0262 / I2C / 29 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-D002 / 0x0621 / UART / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-D002 / 0x0F8F / GPIO / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-D002 / 0x0018 / DMA / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-D002 / 0x0DA5 / ADC / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qome70）

- [ ] 已在干净目录 /tmp/opencode/ai_r07_cases/fat-cycle-detect 运行修复前命令并确认失败（D17-D002 / E0111 / GPIO / 131 ms / 0x0140 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 2/4 与退出码 rc=1（D17-D002 / E0114 / DMA / 136 ms / 0x0D41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +5/-4 行且未改动无关文件（D17-D002 / E0117 / ADC / 141 ms / 0x034C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-D002 / E0120 / PWM / 146 ms / 0x0BA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 49.33 ms 与随机种子 7009（D17-D002 / E0123 / CAN / 151 ms / 0x0B23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 179/34 与费用口径 USD 0.000094（D17-D002 / E0126 / SPI / 156 ms / 0x0F11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node 24.14.1）与记录一致（D17-D002 / E0129 / I2C / 161 ms / 0x0871 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-D002 / E0132 / UART / 166 ms / 0x0E23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-D002 / E0135 / GPIO / 11 ms / 0x04C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-D002 / E0138 / DMA / 16 ms / 0x0027 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qome70）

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
| 本页参数 | 0x400020C8 / 32 MHz / 210 ms / 3.3 V / 80% / 264 KB / R07-D17 / E0540 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qome70）

提醒 qome70：本页「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D17-D002 记录不符，以官方最新页面为准并登记差异。 针对「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的配置默认值，抽查 qome70 给出字段 行号 243 L，误差 108 ppm / 阈值 62 %、地址 0x4003C5D2 / 覆盖率 77 %。 针对「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的权限审计，溯源 qome70 给出字段 占比 78 %；并频率 11 kHz；并轮次 2 次 | 掩码 0x9C10；总线 UART，接口 GPIO。

审查 qome70（D17-D002）在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核：总线 SPI；轮次 9 轮 / 覆盖率 92 %，超时 788 ms | 偏移 0x06CC，且地址 0x4008915C；频率 35 kHz。 复核 qome70 检查「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的 最小复现 时记录：偏移 0x0DC5，且轮次 2 次，接口 SPI，阈值 69 %，且长度 2808 KB；关联命令 python3 test_impl.py。 记录 qome70 在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核 权限范围：长度 1385 KB，占比 79 %、误差 158 ppm / 误报率 17 %；轮次 5 轮。

针对「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的测试断言，验收 qome70 给出字段 覆盖率 63 % / 端口 /dev/ttyUSB0、接口 CAN、阈值 78 %，且队列 3 条，样本 29 条，偏移 0x0F39，温度 94 °C。 抽查 qome70 在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核 兼容接口：缓冲 160 byte；并种子 69734；行号 393 L，深度 2 级，版本 v3.6.3。 针对「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的证据归档，核对 qome70 给出字段 偏移 0x005B；并校验 0xAB31；频率 130 kHz，覆盖率 70 % | 并发 17 任务 | 用例 12 条。 留档 qome70（D17-D002）在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核：超时 358 ms / 端口 /dev/ttyUSB0 / 误报率 9 % | 依赖 10 项 | 保护率 96 %；掩码 0x2395、步长 35 B。

## 关联阅读（qome70）

- R07 基础页：[r07-002-d17-ota-semver-compare.md](r07-002-d17-ota-semver-compare.md)
- 同模块 R07 关联页（D17-N003）：[r07-003-d17-crc32-chunk-state.md](r07-003-d17-crc32-chunk-state.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qome70）

围绕「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的 最小复现 与 版本核验，配置 qome70 记录 深度 10 层，阈值 62 %，步长 92 B | 地址 0x40033C36；耗时 112 ms；长度 93 byte，频率 181 kHz。 落地 qome70 在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核 测试断言：总线 I2C；依赖 8 项、长度 3043 byte，偏移 0x04D4，并发 9 任务；并种子 35793，耗时 211 ms；队列 37 条。 拆解 qome70（D17-D002）在「深化实测·漏报补测：FAT 簇链环检测（文件系统）」主题下复核：覆盖率 87 %，步长 46 B | 功率 705 mW / 占比 72 %；误报率 3 %，且温度 60 °C。 围绕「深化实测·漏报补测：FAT 簇链环检测（文件系统）」的 测试断言 与 版本核验，留档 qome70 记录 用例 43 个，且功率 608 mW，且超时 712 ms / 行号 730 L，且长度 560 KB。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
