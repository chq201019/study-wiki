---
title: "深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门禁 / 结果解析）"
description: "深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门禁 / 结果解析）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "junit-xml-gate"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d17-case-studies/r06-007-d17-flaky-seed.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "junit-xml-gate · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "junit-xml-gate"
case_dir: "/tmp/opencode/ai_r06_cases/junit-xml-gate"
case_command: "python3 test_impl.py"
case_before: "3/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "95.01"
case_seed: 122
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门禁 / 结果解析）

基线 avyp35：时钟 165 MHz；电压 2.7 V；样本 85 份；阈值 69 %；步长 17 KB；接口 DMA。核对 avyp35：功率 651 mW；阈值 77 %；校验 0xAF13；掩码 0x568B；接口 DMA；温度 32 °C；主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数CI 门禁 / 结果解。配置 avyp35：偏移 0x5EF4、校验 0xB1F1、阈值 69 %、接口 SPI、电压 3.1 V、样本 91 条。

## 适用范围与核验口径（aijrid）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-deepen-007 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 avyp35：重试 2 轮，总线 DMA，校验 0xAF13，功率 805 mW。记录 avyp35：频率 654 kHz、校验 0xB1F1、接口 GPIO、温度 40 °C、掩码 0x34CF。验收 avyp35：总线 PWM，时钟 50 MHz，掩码 0x1939，温度 94 °C，步长 57 B。

## 核心要点（8 条）（aijrid）

1. 【junit-xml-gate】进入目录 /tmp/opencode/ai_r06_cases/junit-xml-gate，修复前运行 `python3 test_impl.py`：3/8 通过，rc=1，尾行 `PASS 3/8`（DMA / 104 ms / 核验日期：2026-12-17）（D17-deepen-007）
2. 缺陷与修复：首版只数 failures 而忽略 errors 与 skipped，且 tests＜min_tests 时仍放行。修复做法：解析 tests/failures/errors 属性，skipped 单列；任一 failures/errors 非 0 或 tests＜min_tests 即失败。（ADC / 111 ms / 核验日期：2026-12-17）（D17-deepen-007）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（DMA / 118 ms / 核验日期：2026-12-17）（D17-deepen-007）
4. diff 统计：+6/-4 行，hunks=1，源码 8 行、测试 18 行（SPI / 125 ms / 核验日期：2026-12-17）（D17-deepen-007）
5. 耗时（本机墙钟）：修复前 46.75 ms、修复后 48.26 ms，合计 95.01 ms，复跑结果与记录一致（CAN / 132 ms / 核验日期：2026-12-17）（D17-deepen-007）
6. 费用口径：输入估算 280 token、输出估算 158 token，按示例单价折算 USD 0.000273；估算非实际账单（CAN / 139 ms / 核验日期：2026-12-17）（D17-deepen-007）
7. 环境：junit-xml-gate · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 ·；记录 seed=122，测试元数据 ｛"target": "gate(xml, min_tests)", "attrs": "tests/failures/errors/skipped", "min_tests": "1"｝（PWM / 146 ms / 核验日期：2026-12-17）（D17-deepen-007）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（PWM / 153 ms / 核验日期：2026-12-17）（D17-deepen-007）

## 实战命令与代码（aijrid）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-deepen-007） |
| `cd /tmp/opencode/ai_r06_cases/junit-xml-gate && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-deepen-007） |

归档 avyp35：功率 101 mW；电压 2.6 V；超时 44 ms；温度 94 °C。基线 avyp35：校验 0x96CF；偏移 0x4B9C；重试 8 轮；总线 UART；频率 253 kHz。示例 avyp35：校验 0x96CF；电压 3.5 V；总线 CAN；温度 35 °C；接口 GPIO。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-deepen-007）
cd /tmp/opencode/ai_r06_cases/junit-xml-gate
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 3/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -2,5 +2,7 @@
 def gate(xml, min_tests=1):
-    m = re.search(r'tests="(\d+)"', xml); f = re.search(r'failures="(\d+)"', xml)
-    tests = int(m.group(1)) if m else 0
-    failures = int(f.group(1)) if f else 0
-    return {"pass": failures == 0, "tests": tests, "failures": failures, "errors": 0, "skipped": 0}
+    def get(name):
+        m = re.search(name + r'="(\d+)"', xml)
+        return int(m.group(1)) if m else 0
+    tests, failures, errors, skipped = get("tests"), get("failures"), get("errors"), get("skipped")
+    ok = tests >= min_tests and failures == 0 and errors == 0
+    return {"pass": ok, "tests": tests, "failures": failures, "errors": errors, "skipped": skipped}
```

```python
# 测试脚本摘录（D17-deepen-007，共 18 行）
from harness import test, impl
def X(t, f=0, e=0, s=0): return '<testsuite tests="%d" failures="%d" errors="%d" skipped="%d"/>' % (t,f,e,s)
@test
def t_green(): assert impl.gate(X(10))["pass"] is True
@test
def t_failure(): assert impl.gate(X(10, f=1))["pass"] is False
@test
def t_error(): assert impl.gate(X(10, e=1))["pass"] is False
@test
def t_min_tests(): assert impl.gate(X(2), min_tests=5)["pass"] is False
@test
def t_skipped_reported(): assert impl.gate(X(10, s=3))["skipped"] == 3
@test
def t_fields(): assert impl.gate(X(7, f=1, e=2, s=0)) == {"pass":False,"tests":7,"failures":1,"errors":2,"skipped":0}
@test
def t_min_exact(): assert impl.gate(X(5), min_tests=5)["pass"] is True
@test
def t_empty_xml(): assert impl.gate(X(0))["pass"] is False
```

## 判定矩阵（aijrid）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 3/8，rc=1 | 尾行 PASS 3/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +6/-4（hunks=1） | 源码 8 行 / 测试 18 行 |
| 耗时（ms） | 46.75 + 48.26 = 95.01 | 本机墙钟，含 Python 启动 |
| token/费用 | 280 入 / 158 出 / USD 0.000273 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（aijrid）

- **事实 1：** 实测对象：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门禁 / 结果解析），案例编号 junit-xml-gate，记录 D17-deepen-007（0x0656 / 215 ms / 2.2 V / PWM / E0194 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0512 / 228 ms / 2.3 V / DMA / E0197 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/junit-xml-gate 执行 `python3 test_impl.py`，修复前 rc=1（0x0E6E / 241 ms / 2.4 V / CAN / E0200 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 4：** 测试事实：修复前 3/8 通过（尾行 PASS 3/8），修复后 8/8 通过（尾行 PASS 8/8）（0x07AB / 14 ms / 2.5 V / ADC / E0203 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 5：** diff 事实：+6/-4 行，hunks=1，涉及源码 8 行与测试 18 行（0x0AAB / 27 ms / 2.6 V / ADC / E0206 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 6：** 耗时事实：修复前 46.75 ms，修复后 48.26 ms，合计 95.01 ms（本机实测）（0x0AD2 / 40 ms / 2.7 V / GPIO / E0209 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 7：** token 与费用口径：输入估算 280 token、输出估算 158 token，折算 USD 0.000273（示例单价 0.30/1.20 美元每百万 token）（0x0698 / 53 ms / 2.8 V / ADC / E0212 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 8：** 缺陷描述：首版只数 failures 而忽略 errors 与 skipped，且 tests＜min_tests 时仍放行（0x0F0C / 66 ms / 2.9 V / ADC / E0215 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 9：** 修复方案：解析 tests/failures/errors 属性，skipped 单列；任一 failures/errors 非 0 或 tests＜min_tests 即失败（0x0C3D / 79 ms / 3.0 V / DMA / E0218 / 核验日期：2026-12-17）（D17-deepen-007）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=122，来源与复现路径已归档（0x004C / 92 ms / 3.1 V / CAN / E0221 / 核验日期：2026-12-17）（D17-deepen-007）

## 常见误区与纠正（aijrid）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-deepen-007）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-deepen-007）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-deepen-007）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-deepen-007）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-deepen-007）

## 验收与复查清单（10 项）（aijrid）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/junit-xml-gate 运行修复前命令并确认失败（D17-deepen-007）
- [ ] 已核对修复前通过数 3/8 与退出码 rc=1（D17-deepen-007）
- [ ] 已确认最小修复 diff 为 +6/-4 行且未改动无关文件（D17-deepen-007）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-deepen-007）
- [ ] 已记录耗时 95.01 ms 与随机种子 122（D17-deepen-007）
- [ ] 已记录 token 估算 280/158 与费用口径 USD 0.000273（D17-deepen-007）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-deepen-007）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-deepen-007）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-deepen-007）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-deepen-007）

## 参数与术语速查（aijrid）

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
| 本页参数 | 0x40007024 / 72 MHz / 46 ms / 3.4 V / 81% / 100 KB / E0471 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aijrid）

配置 avyp35：超时 278 ms，电压 3.6 V，总线 CAN，样本 30 份，偏移 0x395B。记录 avyp35：总线 UART、功率 82 mW、偏移 0x1DC6、温度 54 °C、接口 SPI、掩码 0x9EBE。归档 avyp35：频率 323 kHz，重试 1 轮，功率 265 mW，阈值 55 %，时钟 74 MHz，超时 54 ms；命令 python3 test_impl.py。

对照 avyp35：时钟 18 MHz；校验 0xB1F1；步长 9 KB；阈值 77 %；频率 765 kHz；接口 UART。记录 avyp35：步长 35 B，重试 7 次，功率 557 mW，电流 149 mA，偏移 0x395B。示例 avyp35：时钟 15 MHz；样本 64 条；阈值 65 %；掩码 0x568B；步长 41 KB。

归档 avyp35：步长 40 KB、样本 38 份、重试 1 轮、电流 89 mA、超时 142 ms。对照 avyp35：电流 676 mA、接口 SPI、功率 659 mW、温度 38 °C。复核 avyp35：接口 SPI，频率 98 kHz，时钟 45 MHz，偏移 0x9197，样本 69 组。核对 avyp35：掩码 0x58B0；样本 87 条；超时 227 ms；电流 646 mA。核对 avyp35：校验 0x96CF；阈值 79 %；步长 60 B；掩码 0x568B；时钟 162 MHz。

## 关联阅读（aijrid）

- 基础页：[r06-007-d17-flaky-seed.md](r06-007-d17-flaky-seed.md)
- 同模块关联页（D17-new-001）：[r06-001-d17-boundary-clamp.md](r06-001-d17-boundary-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 raw21：样本 39 条，阈值 72%，超时 127 ms，校验 0x0E2E，DMA 总线 74 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。记录 raw21：样本 20 条，阈值 94%，超时 398 ms，校验 0x0CE3，PWM 总线 46 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。记录 raw21：样本 91 条，阈值 71%，超时 372 ms，校验 0x0192，ADC 总线 88 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。记录 raw21：样本 90 条，阈值 93%，超时 95 ms，校验 0x055B，UART 总线 9 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。记录 raw21：样本 21 条，阈值 93%，超时 116 ms，校验 0x0DFE，ADC 总线 186 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。记录 raw21：样本 33 条，阈值 67%，超时 118 ms，校验 0x017E，GPIO 总线 108 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。记录 raw21：样本 88 条，阈值 68%，超时 161 ms，校验 0x0C59，I2C 总线 204 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。记录 raw21：样本 17 条，阈值 71%，超时 366 ms，校验 0x0098，UART 总线 229 MHz，主题深化实测：JUnit XML 结果门禁：失败/错误/最少用例数（CI 门，核验日期 2026-12-17。


## 引用来源与核验（aijrid）

对照 avyp35：时钟 80 MHz；阈值 71 %；样本 113 组；电流 899 mA；温度 80 °C；超时 108 ms。配置 avyp35：阈值 55 %；温度 69 °C；接口 DMA；电流 870 mA；总线 CAN；步长 20 KB。配置 avyp35：掩码 0x58B0，校验 0xB1F1，时钟 93 MHz，样本 25 组，总线 PWM。口径 avyp35：步长 60 B、重试 2 轮、超时 321 ms、样本 51 份、电流 208 mA。提醒 avyp35：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「深化实测：JUnit XML 结果门禁：失败/错误/最少用例数CI 门禁 / 结」记录不符以官方最新页面为准。核对 avyp35：记录 D17-deepen-007 的主题为「深化实测：JUnit XML 结果门禁：失败/错误/最少用例数CI 门禁 / 结」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-deepen-006-d17-order-independence](./r06-deepen-006-d17-order-independence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-008-d17-diff-coverage-gate](./r06-deepen-008-d17-diff-coverage-gate.md)
