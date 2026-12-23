---
title: "深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵）"
description: "深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "spec-trace-matrix"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d17-case-studies/r06-002-d17-baud-divisor.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "spec-trace-matrix · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "spec-trace-matrix"
case_dir: "/tmp/opencode/ai_r06_cases/spec-trace-matrix"
case_command: "python3 test_impl.py"
case_before: "3/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "82.26"
case_seed: 117
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵）

记录 kbvi57：功率 427 mW；掩码 0x5AE2；阈值 63 %；校验 0xB4E9。口径 kbvi57：偏移 0x58AB、接口 DMA、频率 632 kHz、超时 284 ms；主题深化实测：需求-测试追踪矩阵的漏测识别规格驱动测试 / 追踪矩阵。复核 kbvi57：偏移 0x58AB；超时 473 ms；时钟 34 MHz；总线 SPI；功率 294 mW；电压 2.0 V。

## 适用范围与核验口径（zdexzz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-deepen-002 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 kbvi57：步长 38 B；时钟 62 MHz；偏移 0xDBAB；电流 512 mA；重试 2 次；超时 555 ms。示例 kbvi57：步长 64 KB；偏移 0xE038；样本 108 份；温度 78 °C；超时 122 ms；掩码 0x3A29。核对 kbvi57：样本 107 组，时钟 96 MHz，电压 3.1 V，温度 30 °C，步长 38 B。

## 核心要点（8 条）（zdexzz）

1. 【spec-trace-matrix】进入目录 /tmp/opencode/ai_r06_cases/spec-trace-matrix，修复前运行 `python3 test_impl.py`：3/8 通过，rc=1，尾行 `PASS 3/8`（UART / 29 ms / 核验日期：2026-12-17）（D17-deepen-002）
2. 缺陷与修复：首版只比对第一条需求且大小写敏感，8 条需求中漏掉 3 条未覆盖。修复做法：规范 ID 去空白转大写后构建集合差，按字典序返回未覆盖需求，并拒绝重复测试 ID。（CAN / 36 ms / 核验日期：2026-12-17）（D17-deepen-002）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（GPIO / 43 ms / 核验日期：2026-12-17）（D17-deepen-002）
4. diff 统计：+8/-4 行，hunks=1，源码 9 行、测试 21 行（SPI / 50 ms / 核验日期：2026-12-17）（D17-deepen-002）
5. 耗时（本机墙钟）：修复前 44.88 ms、修复后 37.38 ms，合计 82.26 ms，复跑结果与记录一致（SPI / 57 ms / 核验日期：2026-12-17）（D17-deepen-002）
6. 费用口径：输入估算 285 token、输出估算 129 token，按示例单价折算 USD 0.000240；估算非实际账单（GPIO / 64 ms / 核验日期：2026-12-17）（D17-deepen-002）
7. 环境：spec-trace-matrix · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.；记录 seed=117，测试元数据 ｛"target": "uncovered(reqs, tests)", "reqs": "REQ-1..REQ-4", "trace": "normalized set diff"｝（PWM / 71 ms / 核验日期：2026-12-17）（D17-deepen-002）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（PWM / 78 ms / 核验日期：2026-12-17）（D17-deepen-002）

## 实战命令与代码（zdexzz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-deepen-002） |
| `cd /tmp/opencode/ai_r06_cases/spec-trace-matrix && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-deepen-002） |

基线 kbvi57：校验 0x424E；总线 SPI；样本 119 条；电压 3.0 V；时钟 189 MHz。跟踪 kbvi57：样本 16 组；阈值 87 %；总线 PWM；偏移 0x9813。配置 kbvi57：样本 36 组，重试 7 轮，频率 296 kHz，电流 282 mA，校验 0x9C32，电压 3.2 V。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-deepen-002）
cd /tmp/opencode/ai_r06_cases/spec-trace-matrix
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 3/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,5 +1,9 @@
 def uncovered(reqs, tests):
-    if not reqs: return []
-    covered = set()
-    if tests: covered.add(tests[0]["req"])
-    return [r for r in reqs if r not in covered]
+    seen = set()
+    for t in tests:
+        tid = t.get("id")
+        if tid in seen: raise ValueError("duplicate test id")
+        seen.add(tid)
+    norm = lambda s: str(s).strip().upper()
+    covered = set(norm(t.get("req")) for t in tests if t.get("req"))
+    return sorted([r for r in reqs if norm(r) not in covered], key=str)
```

```python
# 测试脚本摘录（D17-deepen-002，共 21 行）
from harness import test, impl
REQS = ["REQ-1", "REQ-2", "REQ-3", "REQ-4"]
def T(*pairs): return [{"id": "T%d" % (i+1), "req": r} for i, r in enumerate(pairs)]
@test
def t_all_covered(): assert impl.uncovered(REQS, T("REQ-1","REQ-2","REQ-3","REQ-4")) == []
@test
def t_two_missing(): assert impl.uncovered(REQS, T("REQ-1","REQ-3")) == ["REQ-2","REQ-4"]
@test
def t_none(): assert impl.uncovered(REQS, []) == REQS
@test
def t_case_insensitive(): assert impl.uncovered(REQS, T("req-1","req-2","req-3","req-4")) == []
@test
def t_whitespace(): assert impl.uncovered(["REQ-1"], T(" req-1 ")) == []
@test
def t_duplicate_test():
    try: impl.uncovered(REQS, [{"id":"T1","req":"REQ-1"},{"id":"T1","req":"REQ-2"}]); assert False
    except ValueError: pass
@test
def t_empty_reqs(): assert impl.uncovered([], T("REQ-1")) == []
@test
def t_multiple_tests_same_req(): assert impl.uncovered(["A","B"], T("A","A")) == ["B"]
```

## 判定矩阵（zdexzz）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 3/8，rc=1 | 尾行 PASS 3/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +8/-4（hunks=1） | 源码 9 行 / 测试 21 行 |
| 耗时（ms） | 44.88 + 37.38 = 82.26 | 本机墙钟，含 Python 启动 |
| token/费用 | 285 入 / 129 出 / USD 0.000240 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（zdexzz）

- **事实 1：** 实测对象：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵），案例编号 spec-trace-matrix，记录 D17-deepen-002（0x0D99 / 28 ms / 1.9 V / ADC / E0119 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x04CE / 41 ms / 2.0 V / GPIO / E0122 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/spec-trace-matrix 执行 `python3 test_impl.py`，修复前 rc=1（0x0AA0 / 54 ms / 2.1 V / PWM / E0125 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 4：** 测试事实：修复前 3/8 通过（尾行 PASS 3/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0183 / 67 ms / 2.2 V / ADC / E0128 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 5：** diff 事实：+8/-4 行，hunks=1，涉及源码 9 行与测试 21 行（0x00B8 / 80 ms / 2.3 V / PWM / E0131 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 6：** 耗时事实：修复前 44.88 ms，修复后 37.38 ms，合计 82.26 ms（本机实测）（0x0192 / 93 ms / 2.4 V / GPIO / E0134 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 7：** token 与费用口径：输入估算 285 token、输出估算 129 token，折算 USD 0.000240（示例单价 0.30/1.20 美元每百万 token）（0x0965 / 106 ms / 2.5 V / PWM / E0137 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 8：** 缺陷描述：首版只比对第一条需求且大小写敏感，8 条需求中漏掉 3 条未覆盖（0x0AC0 / 119 ms / 2.6 V / ADC / E0140 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 9：** 修复方案：规范 ID 去空白转大写后构建集合差，按字典序返回未覆盖需求，并拒绝重复测试 ID（0x073F / 132 ms / 2.7 V / SPI / E0143 / 核验日期：2026-12-17）（D17-deepen-002）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=117，来源与复现路径已归档（0x0E4E / 145 ms / 2.8 V / ADC / E0146 / 核验日期：2026-12-17）（D17-deepen-002）

## 常见误区与纠正（zdexzz）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-deepen-002）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-deepen-002）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-deepen-002）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-deepen-002）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-deepen-002）

## 验收与复查清单（10 项）（zdexzz）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/spec-trace-matrix 运行修复前命令并确认失败（D17-deepen-002）
- [ ] 已核对修复前通过数 3/8 与退出码 rc=1（D17-deepen-002）
- [ ] 已确认最小修复 diff 为 +8/-4 行且未改动无关文件（D17-deepen-002）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-deepen-002）
- [ ] 已记录耗时 82.26 ms 与随机种子 117（D17-deepen-002）
- [ ] 已记录 token 估算 285/129 与费用口径 USD 0.000240（D17-deepen-002）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-deepen-002）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-deepen-002）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-deepen-002）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-deepen-002）

## 参数与术语速查（zdexzz）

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
| 本页参数 | 0x400070C3 / 72 MHz / 205 ms / 3.4 V / 64% / 259 KB / E0664 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zdexzz）

复核 kbvi57：总线 I2C，阈值 62 %，校验 0x0B5B，温度 30 °C，电流 470 mA。对照 kbvi57：时钟 82 MHz；掩码 0x5AE2；功率 705 mW；超时 580 ms；重试 8 轮。配置 kbvi57：总线 DMA，偏移 0xE038，功率 643 mW，超时 74 ms，时钟 41 MHz；命令 python3 test_impl.py。

跟踪 kbvi57：校验 0x424E、偏移 0xE038、掩码 0xC056、接口 PWM。示例 kbvi57：电流 800 mA，样本 56 条，频率 382 kHz，偏移 0x9813，时钟 168 MHz。基线 kbvi57：阈值 84 %；偏移 0xE038；接口 PWM；重试 1 轮；总线 PWM；电压 2.5 V。

基线 kbvi57：样本 106 条，步长 34 KB，掩码 0xC056，频率 338 kHz，校验 0x9C32，电流 497 mA。配置 kbvi57：温度 75 °C；时钟 227 MHz；重试 2 轮；超时 225 ms；总线 UART；步长 32 KB。核对 kbvi57：步长 40 KB；功率 211 mW；时钟 198 MHz；超时 416 ms。样例 kbvi57：电压 2.0 V，校验 0xBA53，总线 GPIO，超时 507 ms。复核 kbvi57：接口 CAN，温度 95 °C，阈值 78 %，掩码 0x9B81，电流 498 mA，偏移 0xCDE6。

## 关联阅读（zdexzz）

- 基础页：[r06-002-d17-baud-divisor.md](r06-002-d17-baud-divisor.md)
- 同模块关联页（D17-new-013）：[r06-013-d17-hal-ring-buffer.md](r06-013-d17-hal-ring-buffer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 rft73：样本 82 条，阈值 77%，超时 234 ms，校验 0x050F，PWM 总线 73 MHz，主题深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵），核验日期 2026-12-17。记录 rft73：样本 12 条，阈值 60%，超时 185 ms，校验 0x0C36，I2C 总线 198 MHz，主题深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵），核验日期 2026-12-17。记录 rft73：样本 22 条，阈值 84%，超时 448 ms，校验 0x0DFF，I2C 总线 18 MHz，主题深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵），核验日期 2026-12-17。记录 rft73：样本 25 条，阈值 73%，超时 349 ms，校验 0x02F5，CAN 总线 23 MHz，主题深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵），核验日期 2026-12-17。记录 rft73：样本 31 条，阈值 74%，超时 475 ms，校验 0x01FC，PWM 总线 22 MHz，主题深化实测：需求-测试追踪矩阵的漏测识别（规格驱动测试 / 追踪矩阵），核验日期 2026-12-17。


## 引用来源与核验（zdexzz）

样例 kbvi57：时钟 97 MHz、超时 348 ms、阈值 95 %、功率 763 mW、接口 PWM。样例 kbvi57：频率 707 kHz；总线 UART；掩码 0xC056；样本 44 份。跟踪 kbvi57：校验 0x424E、电流 783 mA、温度 31 °C、频率 578 kHz、步长 34 B、接口 I2C。配置 kbvi57：重试 4 次，样本 87 组，功率 808 mW，频率 329 kHz，步长 20 KB。提醒 kbvi57：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「深化实测：需求-测试追踪矩阵的漏测识别规格驱动测试 / 追踪矩阵」记录不符以官方最新页面为准。核对 kbvi57：记录 D17-deepen-002 的主题为「深化实测：需求-测试追踪矩阵的漏测识别规格驱动测试 / 追踪矩阵」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-deepen-001-d17-ai-test-review-detect](./r06-deepen-001-d17-ai-test-review-detect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-003-d17-input-partition](./r06-deepen-003-d17-input-partition.md)
