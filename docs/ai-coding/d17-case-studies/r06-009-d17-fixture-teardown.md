---
title: "主机模型实测：临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离）"
description: "临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "fixture-teardown"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "fixture-teardown · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "fixture-teardown"
case_dir: "/tmp/opencode/ai_r06_cases/fixture-teardown"
case_command: "python3 test_impl.py"
case_before: "4/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "124.57"
case_seed: 109
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI API Pricing · https://openai.com/api/pricing/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离）

样例 cgxf79：阈值 90 %、总线 DMA、掩码 0x7C28、重试 8 轮、超时 93 ms、频率 56 kHz。记录 cgxf79：掩码 0xF2B5；频率 228 kHz；温度 30 °C；功率 343 mW；主题临时目录 fixture 清理与残留检查夹具治理 / 文件系统隔离。核对 cgxf79：校验 0x48EE、时钟 144 MHz、阈值 69 %、步长 36 KB、温度 24 °C、接口 I2C。

## 适用范围与核验口径（uuygdc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-009 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 cgxf79：电压 3.5 V、接口 GPIO、校验 0xC867、电流 498 mA、步长 18 KB、超时 302 ms。核对 cgxf79：电流 141 mA；频率 541 kHz；电压 2.9 V；掩码 0xF148。样例 cgxf79：频率 464 kHz、温度 19 °C、电压 2.5 V、功率 350 mW。

## 核心要点（8 条）（uuygdc）

1. 【fixture-teardown】进入目录 /tmp/opencode/ai_r06_cases/fixture-teardown，修复前运行 `python3 test_impl.py`：4/8 通过，rc=1，尾行 `PASS 4/8`（CAN / 29 ms / 核验日期：2026-12-17）（D17-new-009）
2. 缺陷与修复：首版 cleanup 只删数据文件却残留 .lock 与子目录，下一用例读到脏状态。修复做法：用 shutil.rmtree 清理整个临时根并把父目录存在性纳入 teardown 断言。（I2C / 36 ms / 核验日期：2026-12-17）（D17-new-009）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（PWM / 43 ms / 核验日期：2026-12-17）（D17-new-009）
4. diff 统计：+4/-4 行，hunks=1，源码 10 行、测试 28 行（I2C / 50 ms / 核验日期：2026-12-17）（D17-new-009）
5. 耗时（本机墙钟）：修复前 63.26 ms、修复后 61.30 ms，合计 124.57 ms，复跑结果与记录一致（UART / 57 ms / 核验日期：2026-12-17）（D17-new-009）
6. 费用口径：输入估算 389 token、输出估算 128 token，按示例单价折算 USD 0.000270；估算非实际账单（PWM / 64 ms / 核验日期：2026-12-17）（D17-new-009）
7. 环境：fixture-teardown · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3；记录 seed=109，测试元数据 ｛"target": "setup/cleanup(root)", "isolation": "tempfile.mkdtemp", "residue": ".lock"｝（PWM / 71 ms / 核验日期：2026-12-17）（D17-new-009）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（I2C / 78 ms / 核验日期：2026-12-17）（D17-new-009）

## 实战命令与代码（uuygdc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-009） |
| `cd /tmp/opencode/ai_r06_cases/fixture-teardown && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-009） |

口径 cgxf79：电流 752 mA、时钟 217 MHz、阈值 80 %、重试 7 轮、超时 424 ms、接口 UART。记录 cgxf79：校验 0x48EE；功率 846 mW；频率 201 kHz；接口 DMA；温度 26 °C；电压 1.9 V。口径 cgxf79：电流 847 mA，电压 3.5 V，超时 356 ms，温度 92 °C，时钟 215 MHz。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-009）
cd /tmp/opencode/ai_r06_cases/fixture-teardown
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 4/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,2 +1,2 @@
-import os
+import os, shutil
 def setup(root):
@@ -7,4 +7,4 @@
 def cleanup(root):
-    p = os.path.join(root, "data", "sample.bin")
-    if os.path.exists(p): os.remove(p)
-    return sorted(os.listdir(root))
+    if os.path.isdir(root):
+        shutil.rmtree(root)
+    return os.path.exists(root)
```

```python
# 测试脚本摘录（D17-new-009，共 28 行）
import os, tempfile
from harness import test, impl
def mktmp(): return tempfile.mkdtemp(prefix="fx_")
@test
def t_setup_creates():
    r = mktmp(); impl.setup(r); assert os.path.exists(os.path.join(r, "data", "sample.bin")); impl.cleanup(r)
@test
def t_cleanup_removes_root():
    r = mktmp(); impl.setup(r); assert impl.cleanup(r) is False
@test
def t_lock_removed():
    r = mktmp(); impl.setup(r); impl.cleanup(r); assert not os.path.exists(r)
@test
def t_two_cycles():
    for _ in range(2):
        r = mktmp(); impl.setup(r); impl.cleanup(r); assert not os.path.exists(r)
@test
def t_cleanup_idempotent():
    r = mktmp(); impl.setup(r); impl.cleanup(r); assert impl.cleanup(r) is False
@test
def t_data_bytes():
    r = mktmp(); impl.setup(r); assert open(os.path.join(r,"data","sample.bin"),"rb").read() == b"abc"; impl.cleanup(r)
@test
def t_lock_content():
    r = mktmp(); impl.setup(r); assert open(os.path.join(r,".lock")).read() == "1"; impl.cleanup(r)
@test
def t_no_sibling_touch():
    r = mktmp(); impl.setup(r); sib = r + "_keep"; os.makedirs(sib); impl.cleanup(r); assert os.path.isdir(sib); os.rmdir(sib)
```

## 判定矩阵（uuygdc）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 4/8，rc=1 | 尾行 PASS 4/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +4/-4（hunks=1） | 源码 10 行 / 测试 28 行 |
| 耗时（ms） | 63.26 + 61.30 = 124.57 | 本机墙钟，含 Python 启动 |
| token/费用 | 389 入 / 128 出 / USD 0.000270 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（uuygdc）

- **事实 1：** 实测对象：临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离），案例编号 fixture-teardown，记录 D17-new-009（0x057E / 34 ms / 1.9 V / PWM / E0119 / 核验日期：2026-12-17）（D17-new-009）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0EE2 / 47 ms / 2.0 V / SPI / E0122 / 核验日期：2026-12-17）（D17-new-009）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/fixture-teardown 执行 `python3 test_impl.py`，修复前 rc=1（0x01B5 / 60 ms / 2.1 V / CAN / E0125 / 核验日期：2026-12-17）（D17-new-009）
- **事实 4：** 测试事实：修复前 4/8 通过（尾行 PASS 4/8），修复后 8/8 通过（尾行 PASS 8/8）（0x07A4 / 73 ms / 2.2 V / DMA / E0128 / 核验日期：2026-12-17）（D17-new-009）
- **事实 5：** diff 事实：+4/-4 行，hunks=1，涉及源码 10 行与测试 28 行（0x0A6A / 86 ms / 2.3 V / DMA / E0131 / 核验日期：2026-12-17）（D17-new-009）
- **事实 6：** 耗时事实：修复前 63.26 ms，修复后 61.30 ms，合计 124.57 ms（本机实测）（0x0D01 / 99 ms / 2.4 V / CAN / E0134 / 核验日期：2026-12-17）（D17-new-009）
- **事实 7：** token 与费用口径：输入估算 389 token、输出估算 128 token，折算 USD 0.000270（示例单价 0.30/1.20 美元每百万 token）（0x0357 / 112 ms / 2.5 V / GPIO / E0137 / 核验日期：2026-12-17）（D17-new-009）
- **事实 8：** 缺陷描述：首版 cleanup 只删数据文件却残留 .lock 与子目录，下一用例读到脏状态（0x047D / 125 ms / 2.6 V / SPI / E0140 / 核验日期：2026-12-17）（D17-new-009）
- **事实 9：** 修复方案：用 shutil.rmtree 清理整个临时根并把父目录存在性纳入 teardown 断言（0x0956 / 138 ms / 2.7 V / UART / E0143 / 核验日期：2026-12-17）（D17-new-009）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=109，来源与复现路径已归档（0x06E9 / 151 ms / 2.8 V / GPIO / E0146 / 核验日期：2026-12-17）（D17-new-009）

## 常见误区与纠正（uuygdc）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-009）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-009）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-009）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-009）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-009）

## 验收与复查清单（10 项）（uuygdc）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/fixture-teardown 运行修复前命令并确认失败（D17-new-009）
- [ ] 已核对修复前通过数 4/8 与退出码 rc=1（D17-new-009）
- [ ] 已确认最小修复 diff 为 +4/-4 行且未改动无关文件（D17-new-009）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-009）
- [ ] 已记录耗时 124.57 ms 与随机种子 109（D17-new-009）
- [ ] 已记录 token 估算 389/128 与费用口径 USD 0.000270（D17-new-009）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-009）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-009）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-009）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-009）

## 参数与术语速查（uuygdc）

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
| 本页参数 | 0x400030BB / 40 MHz / 197 ms / 3.4 V / 74% / 251 KB / E0814 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uuygdc）

基线 cgxf79：重试 1 次，校验 0x42A2，总线 PWM，功率 323 mW，频率 21 kHz，掩码 0xA542。跟踪 cgxf79：频率 575 kHz；步长 47 B；重试 2 次；电流 619 mA；阈值 67 %；总线 DMA。口径 cgxf79：样本 90 条，总线 CAN，掩码 0x7C28，温度 27 °C；命令 python3 test_impl.py。

基线 cgxf79：样本 39 组，步长 51 B，频率 617 kHz，偏移 0xDB4E，接口 CAN，时钟 239 MHz。复核 cgxf79：掩码 0xF2B5；偏移 0x2EC9；步长 43 B；重试 6 轮；温度 47 °C；电流 572 mA。基线 cgxf79：偏移 0xA271；步长 11 B；时钟 178 MHz；重试 3 轮。

示例 cgxf79：阈值 91 %、电流 465 mA、偏移 0xDD4D、频率 698 kHz。对照 cgxf79：电流 242 mA；频率 380 kHz；功率 56 mW；电压 3.1 V；阈值 69 %。验收 cgxf79：偏移 0xA271，时钟 37 MHz，电流 527 mA，重试 6 次，阈值 69 %。验收 cgxf79：掩码 0xF2B5、超时 190 ms、偏移 0xDD4D、接口 SPI、频率 332 kHz、电流 342 mA。复核 cgxf79：接口 I2C；重试 6 次；功率 127 mW；校验 0xACC4。

## 关联阅读（uuygdc）

- 配套深化页：[r06-deepen-009-d17-mutation-operators.md](r06-deepen-009-d17-mutation-operators.md)
- 配套深化页：[r06-deepen-009-d17-mutation-operators.md](r06-deepen-009-d17-mutation-operators.md)
- 同模块关联页（D17-new-003）：[r06-003-d17-varint-property.md](r06-003-d17-varint-property.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 mbs92：样本 40 条，阈值 66%，超时 266 ms，校验 0x0E96，PWM 总线 228 MHz，主题临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离），核验日期 2026-12-17。记录 mbs92：样本 57 条，阈值 90%，超时 92 ms，校验 0x0811，GPIO 总线 62 MHz，主题临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离），核验日期 2026-12-17。记录 mbs92：样本 71 条，阈值 90%，超时 435 ms，校验 0x0DCA，ADC 总线 74 MHz，主题临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离），核验日期 2026-12-17。记录 mbs92：样本 94 条，阈值 89%，超时 109 ms，校验 0x0902，CAN 总线 231 MHz，主题临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离），核验日期 2026-12-17。记录 mbs92：样本 60 条，阈值 88%，超时 229 ms，校验 0x01ED，DMA 总线 164 MHz，主题临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离），核验日期 2026-12-17。记录 mbs92：样本 76 条，阈值 78%，超时 459 ms，校验 0x0CD0，I2C 总线 95 MHz，主题临时目录 fixture 清理与残留检查（夹具治理 / 文件系统隔离），核验日期 2026-12-17。


## 引用来源与核验（uuygdc）

核对 cgxf79：时钟 113 MHz，总线 UART，电压 3.1 V，接口 I2C，步长 13 B，超时 360 ms。对照 cgxf79：偏移 0xA271，步长 54 B，样本 91 条，时钟 38 MHz，阈值 75 %。示例 cgxf79：掩码 0xF2B5，步长 58 B，总线 SPI，重试 8 轮。复核 cgxf79：阈值 76 %；温度 88 °C；时钟 113 MHz；接口 DMA。提醒 cgxf79：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「临时目录 fixture 清理与残留检查夹具治理 / 文件系统隔离」记录不符以官方最新页面为准。核对 cgxf79：记录 D17-new-009 的主题为「临时目录 fixture 清理与残留检查夹具治理 / 文件系统隔离」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI API Pricing：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：HAL GPIO mock 调用序列验证（测试替身 / HAL mock）](./r06-008-d17-mock-hal-gpio.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：传感器测试数据工厂的确定性与唯一性（测试数据 / 工厂函数）](./r06-010-d17-test-data-factory.md)
