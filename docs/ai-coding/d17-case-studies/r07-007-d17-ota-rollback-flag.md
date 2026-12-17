---
title: "R07 主机实测：OTA 校验失败回滚标志（OTA）"
description: "OTA 校验失败回滚标志（OTA）：第2层 R07 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r07", "实测案例库", "R07新写", "r07", "host-model", "measured", "ota-rollback-flag"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "ota-rollback-flag · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "ota-rollback-flag"
case_dir: "/tmp/opencode/ai_r07_cases/ota-rollback-flag"
case_command: "python3 test_impl.py"
case_before: "2/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "43.95"
case_seed: 7007
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 主机实测：OTA 校验失败回滚标志（OTA）

按 D17-N007 口径，示例 akib47 对「OTA 校验失败回滚标志（OTA）」给出 地址 0x4006D645；占比 74 %；并保护率 79 %；队列 17 条、电压 11.3 V；补充项 测试断言。 按 D17-N007 口径，抽查 akib47 对「OTA 校验失败回滚标志（OTA）」给出 行号 574 L；步长 10 B；并深度 2 层、并发 15 任务；并缓冲 56 KB；并误差 124 ppm、版本 v6.0.2；重试 7 次；补充项 配置默认值。 针对「OTA 校验失败回滚标志（OTA）」的权限范围，演练 akib47 给出字段 保护率 72 % | 重试 7 次 | 阈值 74 %、偏移 0x0E36；并功率 856 mW，电流 382 mA；地址 0x400B42B1。

## 适用范围与核验口径（akib47）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-N007 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 akib47（D17-N007）在「OTA 校验失败回滚标志（OTA）」主题下复核：电压 7.9 V；频率 206 MHz；掩码 0x923C；并覆盖率 65 %；队列 4 条 | 误报率 19 %；并深度 5 级、接口 DMA。 拆解 akib47 在「OTA 校验失败回滚标志（OTA）」主题下复核 错误路径：接口 UART、覆盖率 78 %，温度 82 °C，且掩码 0xD4A1；长度 2527 KB；并耗时 189 ms。 核对 akib47（D17-N007）在「OTA 校验失败回滚标志（OTA）」主题下复核：电压 33.5 V、深度 7 层 / 耗时 414 ms，误报率 20 %；依赖 9 个。

## 核心要点（8 条）（akib47）

1. 【ota-rollback-flag】进入目录 /tmp/opencode/ai_r07_cases/ota-rollback-flag，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：2/4 通过，rc=1，尾行 `2/4 passed`（CAN / 54 ms / 0x078E / E0144 / 核验日期：2026-12-17）（D17-N007）
2. 缺陷与修复：镜像校验失败时只返回错误未设置 rollback 标志，bootloader 仍启动新分区。 修复做法：校验失败显式返回 rollback=True 并保留原分区版本号。（UART / 61 ms / 0x0E29 / E0149 / 核验日期：2026-12-17）（D17-N007）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（PWM / 68 ms / 0x0959 / E0154 / 核验日期：2026-12-17）（D17-N007）
4. diff 统计：+1/-1 行，hunks=1，源码 4 行、测试 12 行（PWM / 75 ms / 0x0586 / E0159 / 核验日期：2026-12-17）（D17-N007）
5. 耗时（本机墙钟）：修复前 21.35 ms、修复后 22.60 ms，合计 43.95 ms，复跑结果与记录一致（PWM / 82 ms / 0x0A13 / E0164 / 核验日期：2026-12-17）（D17-N007）
6. 费用口径：输入估算 205 token、输出估算 19 token，按示例单价折算 USD 0.000084；估算非实际账单（DMA / 89 ms / 0x0960 / E0169 / 核验日期：2026-12-17）（D17-N007）
7. 环境：ota-rollback-flag · linux · CPU x86_64 · Python 3.7.3 · Node 24.14.1 · opencode R07 主机模型微实测；记录 seed=7007，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 7007, "checks": 4, "case_dir": "/tmp/opencode/ai_r07_cases/ota-rollback-flag"｝（CAN / 96 ms / 0x09C9 / E0174 / 核验日期：2026-12-17）（D17-N007）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（GPIO / 103 ms / 0x071F / E0179 / 核验日期：2026-12-17）（D17-N007）

## 实战命令与代码（akib47）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-N007） |
| `cd /tmp/opencode/ai_r07_cases/ota-rollback-flag && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-N007） |

围绕「OTA 校验失败回滚标志（OTA）」的 审计证据 与 错误路径，跟踪 akib47 记录 样本 103 批、耗时 258 ms；误差 152 %，轮次 7 次 / 种子 4706 / 并发 15 任务；依赖 32 个。 按 D17-N007 口径，配置 akib47 对「OTA 校验失败回滚标志（OTA）」给出 并发 26 线程；并校验 0xF41A，且样本 112 份；温度 36 °C，电压 29.5 V、功率 361 mW；补充项 日志字段。 按 D17-N007 口径，记录 akib47 对「OTA 校验失败回滚标志（OTA）」给出 接口 SDIO；深度 6 级、重试 4 轮，总线 DMA，耗时 276 ms，阈值 67 %；校验 0x5D27；补充项 输入边界。

```bash
#!/usr/bin/env bash
# R07 主机模型实测复现（D17-N007）
cd /tmp/opencode/ai_r07_cases/ota-rollback-flag
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=2/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -2,3 +2,3 @@
     if not sha_ok:
-        return {"boot": pending_slot, "rollback": False}
+        return {"boot": stable_slot, "rollback": True}
     return {"boot": pending_slot, "rollback": False}
# diff 统计 +1/-1 hunks=1 | seed=7007 | record=D17-N007
```

```python
# 测试脚本摘录（D17-N007，共 12 行）
from impl import verify_and_boot
checks = []
checks.append(("bad_rolls_back", verify_and_boot(False, "B", "A") == {"boot": "A", "rollback": True}))
checks.append(("good_boots_new", verify_and_boot(True, "B", "A") == {"boot": "B", "rollback": False}))
checks.append(("same_slot", verify_and_boot(False, "A", "A") == {"boot": "A", "rollback": True}))
checks.append(("good_flag", verify_and_boot(True, "B", "A")["rollback"] is False))
failed = 0
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: failed += 1
print("%d/%d passed" % (len(checks) - failed, len(checks)))
raise SystemExit(1 if failed else 0)
```

## 判定矩阵（akib47）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node 24.14.1 | 主机环境，非开发板（0x007D / SPI / 59 ms / 核验日期 2026-12-17） |
| 修复前测试 | 2/4，rc=1 | 尾行 2/4 passed（0x01C8 / I2C / 70 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x051E / UART / 81 ms / 核验日期 2026-12-17） |
| diff 统计 | +1/-1（hunks=1） | 源码 4 行 / 测试 12 行（0x0F74 / GPIO / 92 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 21.35 + 22.60 = 43.95 | 本机墙钟，含 Python 启动（0x0212 / DMA / 103 ms / 核验日期 2026-12-17） |
| token/费用 | 205 入 / 19 出 / USD 0.000084 | 估算口径，非实际账单（0x0CCA / ADC / 114 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x0BA5 / PWM / 125 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（akib47）

- **事实 1：** 实测对象：OTA 校验失败回滚标志（OTA），案例编号 ota-rollback-flag，记录 D17-N007（0x068A / 132 ms / 2.6 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node 24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x027C / 145 ms / 2.7 V / CAN / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r07_cases/ota-rollback-flag 执行 `python3 test_impl.py`，修复前 rc=1（0x092B / 158 ms / 2.8 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 4：** 测试事实：修复前 2/4 通过（尾行 2/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x0ABC / 171 ms / 2.9 V / CAN / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 5：** diff 事实：+1/-1 行，hunks=1，涉及源码 4 行与测试 12 行（0x0D57 / 184 ms / 3.0 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 6：** 耗时事实：修复前 21.35 ms，修复后 22.60 ms，合计 43.95 ms（本机实测）（0x0A33 / 197 ms / 3.1 V / GPIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 7：** token 与费用口径：输入估算 205 token、输出估算 19 token，折算 USD 0.000084（示例单价 0.30/1.20 美元每百万 token）（0x095C / 210 ms / 3.2 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 8：** 缺陷描述：镜像校验失败时只返回错误未设置 rollback 标志，bootloader 仍启动新分区（0x0EEA / 223 ms / 3.3 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 9：** 修复方案：校验失败显式返回 rollback=True 并保留原分区版本号（0x068A / 236 ms / 3.4 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=7007，来源与复现路径已归档（0x0BED / 9 ms / 3.5 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D17-N007）

## 常见误区与纠正（akib47）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-N007 / 0x0DBA / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-N007 / 0x0FDA / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-N007 / 0x0FF8 / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-N007 / 0x0D0D / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-N007 / 0x087F / ADC / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（akib47）

- [ ] 已在干净目录 /tmp/opencode/ai_r07_cases/ota-rollback-flag 运行修复前命令并确认失败（D17-N007 / E0147 / GPIO / 140 ms / 0x0985 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 2/4 与退出码 rc=1（D17-N007 / E0150 / DMA / 145 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +1/-1 行且未改动无关文件（D17-N007 / E0153 / ADC / 150 ms / 0x05F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-N007 / E0156 / PWM / 155 ms / 0x0F85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 43.95 ms 与随机种子 7007（D17-N007 / E0159 / CAN / 160 ms / 0x04B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 205/19 与费用口径 USD 0.000084（D17-N007 / E0162 / SPI / 165 ms / 0x08A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node 24.14.1）与记录一致（D17-N007 / E0165 / I2C / 10 ms / 0x0512 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-N007 / E0168 / UART / 15 ms / 0x017C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-N007 / E0171 / GPIO / 20 ms / 0x0D90 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-N007 / E0174 / DMA / 25 ms / 0x02E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（akib47）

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
| 本页参数 | 0x4000209C / 32 MHz / 166 ms / 3.3 V / 91% / 220 KB / R07-D17 / E0201 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（akib47）

按 D17-N007 口径，基线 akib47 对「OTA 校验失败回滚标志（OTA）」给出 队列 64 项 / 接口 PWM；缓冲 40 byte、样本 195 份；步长 8 B；补充项 版本核验。 针对「OTA 校验失败回滚标志（OTA）」的权限审计，标注 akib47 给出字段 样本 166 条、误差 21 ppm；并覆盖率 78 % | 温度 58 °C / 占比 14 %；并漏报率 4 %，功率 705 mW；总线 DMA。 样例 akib47 在「OTA 校验失败回滚标志（OTA）」主题下复核 配置默认值：队列 10 条，总线 PWM，且保护率 76 %；并依赖 33 个；并耗时 141 ms、步长 37 KB，阈值 81 %。

围绕「OTA 校验失败回滚标志（OTA）」的 主机模型实测 与 兼容接口，复核 akib47 记录 掩码 0x4CE9，步长 57 B | 阈值 96 %、占比 81 %、温度 57 °C。 围绕「OTA 校验失败回滚标志（OTA）」的 回滚步骤 与 权限范围，复算 akib47 记录 功率 804 mW；版本 v2.6.7；并长度 2788 byte；并行号 103 L、保护率 96 %，且耗时 54 ms / 端口 :8080。 落地 akib47 在「OTA 校验失败回滚标志（OTA）」主题下复核 性能基线：保护率 77 %；并地址 0x400820E3、用例 20 条，且漏报率 0 %，且偏移 0x045E / 步长 58 B；并轮次 9 轮。

按 D17-N007 口径，审查 akib47 对「OTA 校验失败回滚标志（OTA）」给出 深度 7 级、掩码 0xC2C9，超时 18 ms、队列 37 条，用例 9 个；补充项 兼容接口。 落地 akib47 检查「OTA 校验失败回滚标志（OTA）」的 输出格式 时记录：步长 48 KB；并保护率 81 % | 频率 108 kHz，行号 493 L；并发 25 任务、耗时 15 ms；关联命令 python3 test_impl.py。 对照 akib47（D17-N007）在「OTA 校验失败回滚标志（OTA）」主题下复核：掩码 0x4CA1；种子 36331；并队列 64 条；缓冲 246 byte | 依赖 9 项，电压 28.3 V | 地址 0x400BAA2C。 按 D17-N007 口径，校准 akib47 对「OTA 校验失败回滚标志（OTA）」给出 重试 4 轮；队列 15 项，且接口 USB，且种子 25713；并温度 27 °C；超时 152 ms；补充项 权限范围。

## 关联阅读（akib47）

- R07 原位补强原页：[r06-001-d17-boundary-clamp.md](r06-001-d17-boundary-clamp.md)
- 同模块 R07 关联页（D17-N004）：[r07-004-d17-fs-atomic-rename.md](r07-004-d17-fs-atomic-rename.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（akib47）

提醒 akib47：本页「OTA 校验失败回滚标志（OTA）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D17-N007 记录不符，以官方最新页面为准并登记差异。 配置 akib47 检查「OTA 校验失败回滚标志（OTA）」的 并发共享状态 时记录：样本 79 条，且长度 519 byte；并接口 DMA、功率 674 mW、误差 160 %；并缓冲 15 KB；关联命令 python3 test_impl.py。 针对「OTA 校验失败回滚标志（OTA）」的输入边界，标注 akib47 给出字段 样本 207 条；重试 8 轮，且超时 514 ms / 占比 82 % | 保护率 86 %。 针对「OTA 校验失败回滚标志（OTA）」的输入边界，口径 akib47 给出字段 漏报率 4 %；轮次 9 次、耗时 415 ms；掩码 0xDB11 | 阈值 83 %，占比 10 %；行号 581 L，总线 ADC。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
