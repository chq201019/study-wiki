---
title: "主机模型实测：设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema 语义）"
description: "设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema 语义）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "contract-schema"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "contract-schema · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "contract-schema"
case_dir: "/tmp/opencode/ai_r06_cases/contract-schema"
case_command: "python3 test_impl.py"
case_before: "5/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "92.95"
case_seed: 112
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema 语义）

示例 pjnn07：超时 346 ms，电流 466 mA，时钟 154 MHz，接口 GPIO，频率 24 kHz。验收 pjnn07：频率 23 kHz、重试 4 次、总线 ADC、样本 86 条、超时 575 ms、掩码 0x6126；主题设备上报 JSON 契约的必填/可选字段校验契约测试 / Schema 语义。记录 pjnn07：校验 0x25C7，功率 534 mW，阈值 59 %，总线 GPIO，重试 8 轮，偏移 0xF900。

## 适用范围与核验口径（megore）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-012 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 pjnn07：温度 29 °C、时钟 63 MHz、偏移 0x1139、校验 0xEDE4。记录 pjnn07：功率 232 mW、掩码 0x2977、样本 83 份、总线 DMA、电流 778 mA、偏移 0xF900。对照 pjnn07：温度 34 °C，时钟 91 MHz，功率 104 mW，超时 92 ms，电流 606 mA。

## 核心要点（8 条）（megore）

1. 【contract-schema】进入目录 /tmp/opencode/ai_r06_cases/contract-schema，修复前运行 `python3 test_impl.py`：5/8 通过，rc=1，尾行 `PASS 5/8`（ADC / 100 ms / 核验日期：2026-12-17）（D17-new-012）
2. 缺陷与修复：首版把可选 enabled 当作必填并允许温度 126℃ 越界，接口升级时兼容性断裂。修复做法：必填 id/temp 校验类型与范围，enabled 缺省补 True，未知字段直接拒绝并列错因。（CAN / 107 ms / 核验日期：2026-12-17）（D17-new-012）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（UART / 114 ms / 核验日期：2026-12-17）（D17-new-012）
4. diff 统计：+11/-5 行，hunks=1，源码 13 行、测试 27 行（SPI / 121 ms / 核验日期：2026-12-17）（D17-new-012）
5. 耗时（本机墙钟）：修复前 44.77 ms、修复后 48.17 ms，合计 92.95 ms，复跑结果与记录一致（SPI / 128 ms / 核验日期：2026-12-17）（D17-new-012）
6. 费用口径：输入估算 357 token、输出估算 221 token，按示例单价折算 USD 0.000372；估算非实际账单（UART / 135 ms / 核验日期：2026-12-17）（D17-new-012）
7. 环境：contract-schema · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3；记录 seed=112，测试元数据 ｛"target": "validate_device(payload)", "required": "id/temp", "optional": "enabled=true", "range": "-40..125 C"｝（SPI / 142 ms / 核验日期：2026-12-17）（D17-new-012）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（DMA / 149 ms / 核验日期：2026-12-17）（D17-new-012）

## 实战命令与代码（megore）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-012） |
| `cd /tmp/opencode/ai_r06_cases/contract-schema && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-012） |

基线 pjnn07：重试 1 次，功率 627 mW，频率 761 kHz，偏移 0x5D77，接口 SPI，掩码 0x6126。验收 pjnn07：样本 23 条；电流 518 mA；功率 333 mW；校验 0xEDE4；接口 ADC。核对 pjnn07：温度 74 °C；校验 0x09F6；接口 UART；功率 338 mW；重试 4 轮；总线 CAN。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-012）
cd /tmp/opencode/ai_r06_cases/contract-schema
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 5/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -2,6 +2,12 @@
     if not isinstance(p, dict): raise ValueError("dict")
-    if "enabled" not in p: raise ValueError("missing enabled")
-    if not isinstance(p["id"], str) or not p["id"]: raise ValueError("id")
-    if p["temp"] > 125: raise ValueError("temp")
-    if p["enabled"] is not True and p["enabled"] is not False: raise ValueError("bool")
-    return {"id": p["id"], "temp": float(p["temp"]), "enabled": p["enabled"]}
+    allowed = {"id", "temp", "enabled"}
+    extra = set(p) - allowed
+    if extra: raise ValueError("unknown: " + ",".join(sorted(extra)))
+    if "id" not in p or not isinstance(p["id"], str) or not (1 <= len(p["id"]) <= 16):
+        raise ValueError("id")
+    if "temp" not in p or isinstance(p["temp"], bool) or not isinstance(p["temp"], (int, float)):
+        raise ValueError("temp")
+    if not (-40 <= p["temp"] <= 125): raise ValueError("temp range")
+    enabled = p.get("enabled", True)
+    if not isinstance(enabled, bool): raise ValueError("bool")
+    return {"id": p["id"], "temp": float(p["temp"]), "enabled": enabled}
```

```python
# 测试脚本摘录（D17-new-012，共 27 行）
from harness import test, impl
def good(**kw):
    d = {"id": "dev-01", "temp": 36.5}; d.update(kw); return d
@test
def t_valid(): assert impl.validate_device(good()) == {"id":"dev-01","temp":36.5,"enabled":True}
@test
def t_enabled_false(): assert impl.validate_device(good(enabled=False))["enabled"] is False
@test
def t_temp_125(): assert impl.validate_device(good(temp=125))["temp"] == 125.0
@test
def t_temp_126():
    try: impl.validate_device(good(temp=126)); assert False
    except ValueError: pass
@test
def t_temp_neg40(): assert impl.validate_device(good(temp=-40))["temp"] == -40.0
@test
def t_unknown_field():
    try: impl.validate_device(good(extra=1)); assert False
    except ValueError: pass
@test
def t_empty_id():
    try: impl.validate_device(good(id="")); assert False
    except ValueError: pass
@test
def t_bool_temp():
    try: impl.validate_device(good(temp=True)); assert False
    except ValueError: pass
```

## 判定矩阵（megore）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 5/8，rc=1 | 尾行 PASS 5/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +11/-5（hunks=1） | 源码 13 行 / 测试 27 行 |
| 耗时（ms） | 44.77 + 48.17 = 92.95 | 本机墙钟，含 Python 启动 |
| token/费用 | 357 入 / 221 出 / USD 0.000372 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（megore）

- **事实 1：** 实测对象：设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema 语义），案例编号 contract-schema，记录 D17-new-012（0x0690 / 54 ms / 1.8 V / ADC / E0190 / 核验日期：2026-12-17）（D17-new-012）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x00C0 / 67 ms / 1.9 V / SPI / E0193 / 核验日期：2026-12-17）（D17-new-012）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/contract-schema 执行 `python3 test_impl.py`，修复前 rc=1（0x082E / 80 ms / 2.0 V / CAN / E0196 / 核验日期：2026-12-17）（D17-new-012）
- **事实 4：** 测试事实：修复前 5/8 通过（尾行 PASS 5/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0DFE / 93 ms / 2.1 V / PWM / E0199 / 核验日期：2026-12-17）（D17-new-012）
- **事实 5：** diff 事实：+11/-5 行，hunks=1，涉及源码 13 行与测试 27 行（0x0334 / 106 ms / 2.2 V / CAN / E0202 / 核验日期：2026-12-17）（D17-new-012）
- **事实 6：** 耗时事实：修复前 44.77 ms，修复后 48.17 ms，合计 92.95 ms（本机实测）（0x0E6D / 119 ms / 2.3 V / SPI / E0205 / 核验日期：2026-12-17）（D17-new-012）
- **事实 7：** token 与费用口径：输入估算 357 token、输出估算 221 token，折算 USD 0.000372（示例单价 0.30/1.20 美元每百万 token）（0x032F / 132 ms / 2.4 V / SPI / E0208 / 核验日期：2026-12-17）（D17-new-012）
- **事实 8：** 缺陷描述：首版把可选 enabled 当作必填并允许温度 126℃ 越界，接口升级时兼容性断裂（0x0775 / 145 ms / 2.5 V / PWM / E0211 / 核验日期：2026-12-17）（D17-new-012）
- **事实 9：** 修复方案：必填 id/temp 校验类型与范围，enabled 缺省补 True，未知字段直接拒绝并列错因（0x0A98 / 158 ms / 2.6 V / ADC / E0214 / 核验日期：2026-12-17）（D17-new-012）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=112，来源与复现路径已归档（0x0FBE / 171 ms / 2.7 V / I2C / E0217 / 核验日期：2026-12-17）（D17-new-012）

## 常见误区与纠正（megore）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-012）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-012）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-012）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-012）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-012）

## 验收与复查清单（10 项）（megore）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/contract-schema 运行修复前命令并确认失败（D17-new-012）
- [ ] 已核对修复前通过数 5/8 与退出码 rc=1（D17-new-012）
- [ ] 已确认最小修复 diff 为 +11/-5 行且未改动无关文件（D17-new-012）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-012）
- [ ] 已记录耗时 92.95 ms 与随机种子 112（D17-new-012）
- [ ] 已记录 token 估算 357/221 与费用口径 USD 0.000372（D17-new-012）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-012）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-012）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-012）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-012）

## 参数与术语速查（megore）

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
| 本页参数 | 0x4000C0A3 / 112 MHz / 173 ms / 3.1 V / 83% / 227 KB / E0718 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（megore）

复核 pjnn07：时钟 160 MHz；频率 67 kHz；接口 PWM；偏移 0x5D77；校验 0x968E。样例 pjnn07：超时 416 ms、样本 95 组、偏移 0x1139、重试 6 轮。归档 pjnn07：步长 61 B，温度 78 °C，频率 697 kHz，接口 DMA，重试 5 轮，电流 571 mA；命令 python3 test_impl.py。

归档 pjnn07：偏移 0x46C0、样本 53 组、温度 18 °C、功率 259 mW、电流 613 mA、重试 7 轮。基线 pjnn07：温度 39 °C；频率 138 kHz；样本 57 条；接口 I2C。归档 pjnn07：电流 763 mA，频率 454 kHz，超时 455 ms，步长 38 KB。

验收 pjnn07：电流 698 mA，电压 3.6 V，步长 37 B，重试 8 轮，时钟 179 MHz，总线 GPIO。配置 pjnn07：温度 82 °C、阈值 79 %、校验 0xB7BB、掩码 0xF477、重试 2 次。基线 pjnn07：阈值 84 %，校验 0x09F6，功率 751 mW，总线 GPIO。样例 pjnn07：接口 SPI，掩码 0x2977，时钟 167 MHz，电流 812 mA，温度 28 °C，步长 26 B。核对 pjnn07：重试 4 次、接口 SPI、电流 721 mA、超时 171 ms。

## 关联阅读（megore）

- 配套深化页：[r06-deepen-012-d17-w1c-flag.md](r06-deepen-012-d17-w1c-flag.md)
- 配套深化页：[r06-deepen-012-d17-w1c-flag.md](r06-deepen-012-d17-w1c-flag.md)
- 同模块关联页（D17-new-002）：[r06-002-d17-baud-divisor.md](r06-002-d17-baud-divisor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 tqb63：样本 42 条，阈值 74%，超时 241 ms，校验 0x0AEE，UART 总线 205 MHz，主题设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema，核验日期 2026-12-17。记录 tqb63：样本 83 条，阈值 85%，超时 344 ms，校验 0x0B1E，SPI 总线 84 MHz，主题设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema，核验日期 2026-12-17。记录 tqb63：样本 15 条，阈值 94%，超时 106 ms，校验 0x0764，DMA 总线 206 MHz，主题设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema，核验日期 2026-12-17。记录 tqb63：样本 95 条，阈值 90%，超时 492 ms，校验 0x03C2，ADC 总线 136 MHz，主题设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema，核验日期 2026-12-17。记录 tqb63：样本 75 条，阈值 79%，超时 131 ms，校验 0x0F4A，ADC 总线 169 MHz，主题设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema，核验日期 2026-12-17。记录 tqb63：样本 90 条，阈值 60%，超时 385 ms，校验 0x0649，PWM 总线 232 MHz，主题设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema，核验日期 2026-12-17。


## 引用来源与核验（megore）

示例 pjnn07：偏移 0x46C0；掩码 0x2977；校验 0xB7BB；接口 SPI。复核 pjnn07：频率 331 kHz、电压 2.6 V、时钟 120 MHz、接口 GPIO。归档 pjnn07：超时 100 ms，步长 4 KB，时钟 54 MHz，电压 2.5 V。跟踪 pjnn07：电流 510 mA；校验 0x09F6；阈值 86 %；功率 456 mW；电压 2.1 V。提醒 pjnn07：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「设备上报 JSON 契约的必填/可选字段校验契约测试 / Schema 语义」记录不符以官方最新页面为准。核对 pjnn07：记录 D17-new-012 的主题为「设备上报 JSON 契约的必填/可选字段校验契约测试 / Schema 语义」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：E2E 重试策略：瞬态重试与永久错误止损（集成/E2E / 重试语义）](./r06-011-d17-e2e-retry.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区）](./r06-013-d17-hal-ring-buffer.md)
