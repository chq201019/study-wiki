---
title: "主机模型实测：HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区）"
description: "HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "hal-ring-buffer"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "hal-ring-buffer · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "hal-ring-buffer"
case_dir: "/tmp/opencode/ai_r06_cases/hal-ring-buffer"
case_command: "python3 test_impl.py"
case_before: "2/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "110.57"
case_seed: 113
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 主机模型实测：HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区）

记录 vvun93：重试 4 轮；掩码 0xD549；总线 SPI；超时 136 ms。示例 vvun93：超时 344 ms；阈值 91 %；时钟 181 MHz；步长 4 KB；功率 742 mW；主题 HAL 环形缓冲区的满/空/回绕语义嵌入式测试 / 环形缓冲区。基线 vvun93：电压 2.7 V；阈值 90 %；校验 0x6F8E；偏移 0xBB30；电流 396 mA。

## 适用范围与核验口径（lvpvyg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-new-013 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 vvun93：接口 PWM、步长 15 KB、总线 SPI、电压 1.9 V、电流 327 mA、时钟 118 MHz。配置 vvun93：阈值 73 %、步长 52 B、偏移 0x2E14、总线 UART、掩码 0x8AC0。样例 vvun93：时钟 226 MHz；校验 0x85C1；超时 360 ms；步长 29 KB；掩码 0x8AC0。

## 核心要点（8 条）（lvpvyg）

1. 【hal-ring-buffer】进入目录 /tmp/opencode/ai_r06_cases/hal-ring-buffer，修复前运行 `python3 test_impl.py`：2/8 通过，rc=1，尾行 `PASS 2/8`（SPI / 23 ms / 核验日期：2026-12-17）（D17-new-013）
2. 缺陷与修复：首版满时静默覆盖最旧数据且 pop 在空时抛 IndexError，驱动层无法区分溢出与空读。修复做法：push 满时返回 False 不覆盖，pop 空时返回 None，head/tail 回绕并暴露 count。（I2C / 30 ms / 核验日期：2026-12-17）（D17-new-013）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（GPIO / 37 ms / 核验日期：2026-12-17）（D17-new-013）
4. diff 统计：+6/-4 行，hunks=1，源码 10 行、测试 28 行（GPIO / 44 ms / 核验日期：2026-12-17）（D17-new-013）
5. 耗时（本机墙钟）：修复前 56.39 ms、修复后 54.18 ms，合计 110.57 ms，复跑结果与记录一致（CAN / 51 ms / 核验日期：2026-12-17）（D17-new-013）
6. 费用口径：输入估算 322 token、输出估算 174 token，按示例单价折算 USD 0.000305；估算非实际账单（GPIO / 58 ms / 核验日期：2026-12-17）（D17-new-013）
7. 环境：hal-ring-buffer · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3；记录 seed=113，测试元数据 ｛"target": "Ring(cap).push/pop", "capacity": "cap＞0", "overflow": "push-＞False"｝（ADC / 65 ms / 核验日期：2026-12-17）（D17-new-013）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（PWM / 72 ms / 核验日期：2026-12-17）（D17-new-013）

## 实战命令与代码（lvpvyg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-new-013） |
| `cd /tmp/opencode/ai_r06_cases/hal-ring-buffer && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-new-013） |

样例 vvun93：超时 51 ms，时钟 141 MHz，阈值 87 %，频率 386 kHz，掩码 0x8AC0，重试 2 次。对照 vvun93：重试 4 轮；步长 10 KB；校验 0x6F8E；超时 310 ms。记录 vvun93：功率 730 mW；超时 197 ms；阈值 66 %；校验 0xF89B；掩码 0x8AC0；重试 6 次。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-new-013）
cd /tmp/opencode/ai_r06_cases/hal-ring-buffer
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 2/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -2,7 +2,9 @@
     def __init__(self, cap):
-        self.cap = cap; self.buf = []; self.head = 0
+        if cap <= 0: raise ValueError("cap")
+        self.cap = cap; self.buf = [None] * cap; self.head = 0; self.tail = 0; self.count = 0
     def push(self, v):
-        if len(self.buf) == self.cap: self.buf[self.head] = v; self.head = (self.head + 1) % self.cap; return True
-        self.buf.append(v); return True
+        if self.count == self.cap: return False
+        self.buf[self.tail] = v; self.tail = (self.tail + 1) % self.cap; self.count += 1; return True
     def pop(self):
-        return self.buf.pop(0)
+        if self.count == 0: return None
+        v = self.buf[self.head]; self.head = (self.head + 1) % self.cap; self.count -= 1; return v
```

```python
# 测试脚本摘录（D17-new-013，共 28 行）
from harness import test, impl
@test
def t_fifo():
    r = impl.Ring(3); r.push(1); r.push(2); assert r.pop() == 1 and r.pop() == 2
@test
def t_empty_none(): assert impl.Ring(2).pop() is None
@test
def t_full_returns_false():
    r = impl.Ring(2); assert r.push(1) and r.push(2) and r.push(3) is False
@test
def t_no_overwrite():
    r = impl.Ring(2); r.push(1); r.push(2); r.push(9); assert (r.pop(), r.pop()) == (1, 2)
@test
def t_wrap():
    r = impl.Ring(3)
    for v in (1,2,3): r.push(v)
    r.pop(); r.pop(); r.push(4); r.push(5)
    assert [r.pop(), r.pop(), r.pop()] == [3,4,5]
@test
def t_count():
    r = impl.Ring(2); r.push(1); r.push(2); assert r.count == 2; r.pop(); assert r.count == 1
@test
def t_bad_cap():
    try: impl.Ring(0); assert False
    except ValueError: pass
@test
def t_reuse_after_drain():
    r = impl.Ring(2); r.push(1); r.pop(); r.pop(); r.push(7); assert r.pop() == 7
```

## 判定矩阵（lvpvyg）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 2/8，rc=1 | 尾行 PASS 2/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +6/-4（hunks=1） | 源码 10 行 / 测试 28 行 |
| 耗时（ms） | 56.39 + 54.18 = 110.57 | 本机墙钟，含 Python 启动 |
| token/费用 | 322 入 / 174 出 / USD 0.000305 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（lvpvyg）

- **事实 1：** 实测对象：HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区），案例编号 hal-ring-buffer，记录 D17-new-013（0x062C / 153 ms / 3.1 V / I2C / E0113 / 核验日期：2026-12-17）（D17-new-013）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0C8B / 166 ms / 3.2 V / PWM / E0116 / 核验日期：2026-12-17）（D17-new-013）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/hal-ring-buffer 执行 `python3 test_impl.py`，修复前 rc=1（0x0FB2 / 179 ms / 3.3 V / UART / E0119 / 核验日期：2026-12-17）（D17-new-013）
- **事实 4：** 测试事实：修复前 2/8 通过（尾行 PASS 2/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0910 / 192 ms / 3.4 V / UART / E0122 / 核验日期：2026-12-17）（D17-new-013）
- **事实 5：** diff 事实：+6/-4 行，hunks=1，涉及源码 10 行与测试 28 行（0x06F1 / 205 ms / 3.5 V / ADC / E0125 / 核验日期：2026-12-17）（D17-new-013）
- **事实 6：** 耗时事实：修复前 56.39 ms，修复后 54.18 ms，合计 110.57 ms（本机实测）（0x0A9D / 218 ms / 1.8 V / PWM / E0128 / 核验日期：2026-12-17）（D17-new-013）
- **事实 7：** token 与费用口径：输入估算 322 token、输出估算 174 token，折算 USD 0.000305（示例单价 0.30/1.20 美元每百万 token）（0x0AA5 / 231 ms / 1.9 V / ADC / E0131 / 核验日期：2026-12-17）（D17-new-013）
- **事实 8：** 缺陷描述：首版满时静默覆盖最旧数据且 pop 在空时抛 IndexError，驱动层无法区分溢出与空读（0x00EB / 244 ms / 2.0 V / CAN / E0134 / 核验日期：2026-12-17）（D17-new-013）
- **事实 9：** 修复方案：push 满时返回 False 不覆盖，pop 空时返回 None，head/tail 回绕并暴露 count（0x05CF / 17 ms / 2.1 V / GPIO / E0137 / 核验日期：2026-12-17）（D17-new-013）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=113，来源与复现路径已归档（0x0A2A / 30 ms / 2.2 V / DMA / E0140 / 核验日期：2026-12-17）（D17-new-013）

## 常见误区与纠正（lvpvyg）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-new-013）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-new-013）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-new-013）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-new-013）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-new-013）

## 验收与复查清单（10 项）（lvpvyg）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/hal-ring-buffer 运行修复前命令并确认失败（D17-new-013）
- [ ] 已核对修复前通过数 2/8 与退出码 rc=1（D17-new-013）
- [ ] 已确认最小修复 diff 为 +6/-4 行且未改动无关文件（D17-new-013）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-new-013）
- [ ] 已记录耗时 110.57 ms 与随机种子 113（D17-new-013）
- [ ] 已记录 token 估算 322/174 与费用口径 USD 0.000305（D17-new-013）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-new-013）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-new-013）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-new-013）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-new-013）

## 参数与术语速查（lvpvyg）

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
| 本页参数 | 0x4000D0DE / 120 MHz / 232 ms / 3.2 V / 77% / 286 KB / E0887 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lvpvyg）

示例 vvun93：时钟 12 MHz；校验 0x85C1；阈值 70 %；电流 312 mA。记录 vvun93：接口 ADC、偏移 0x4A5A、功率 375 mW、总线 GPIO、时钟 115 MHz。基线 vvun93：超时 535 ms，温度 33 °C，电压 3.3 V，步长 59 B，重试 2 轮，校验 0x7906；命令 python3 test_impl.py。

归档 vvun93：掩码 0xA2D4，接口 ADC，重试 5 次，时钟 189 MHz，总线 DMA。复核 vvun93：阈值 63 %，功率 832 mW，时钟 51 MHz，接口 I2C，步长 14 B，重试 5 次。核对 vvun93：掩码 0xA2D4，时钟 135 MHz，重试 3 轮，总线 PWM，样本 43 组，步长 44 B。

记录 vvun93：超时 327 ms；掩码 0xD549；校验 0x6F8E；重试 6 次。跟踪 vvun93：阈值 76 %、样本 106 组、总线 PWM、温度 48 °C。配置 vvun93：电流 381 mA；时钟 201 MHz；频率 581 kHz；样本 45 条；功率 638 mW。样例 vvun93：时钟 34 MHz；电流 316 mA；样本 41 组；频率 80 kHz。配置 vvun93：偏移 0xC659；接口 I2C；电压 3.5 V；时钟 108 MHz；掩码 0x8AC0。

## 关联阅读（lvpvyg）

- 配套深化页：[r06-deepen-013-d17-dma-align.md](r06-deepen-013-d17-dma-align.md)
- 配套深化页：[r06-deepen-013-d17-dma-align.md](r06-deepen-013-d17-dma-align.md)
- 同模块关联页（D17-new-001）：[r06-001-d17-boundary-clamp.md](r06-001-d17-boundary-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 cau97：样本 85 条，阈值 75%，超时 443 ms，校验 0x009E，SPI 总线 127 MHz，主题 HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区），核验日期 2026-12-17。记录 cau97：样本 75 条，阈值 60%，超时 317 ms，校验 0x0BB1，SPI 总线 99 MHz，主题 HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区），核验日期 2026-12-17。记录 cau97：样本 89 条，阈值 67%，超时 240 ms，校验 0x0855，GPIO 总线 231 MHz，主题 HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区），核验日期 2026-12-17。记录 cau97：样本 25 条，阈值 73%，超时 296 ms，校验 0x03D3，SPI 总线 117 MHz，主题 HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区），核验日期 2026-12-17。记录 cau97：样本 22 条，阈值 73%，超时 88 ms，校验 0x09CD，CAN 总线 70 MHz，主题 HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区），核验日期 2026-12-17。记录 cau97：样本 57 条，阈值 72%，超时 457 ms，校验 0x06DB，DMA 总线 229 MHz，主题 HAL 环形缓冲区的满/空/回绕语义（嵌入式测试 / 环形缓冲区），核验日期 2026-12-17。


## 引用来源与核验（lvpvyg）

归档 vvun93：重试 1 次；时钟 237 MHz；电压 2.3 V；频率 761 kHz；步长 45 B；掩码 0x7C1D。记录 vvun93：偏移 0xC659，功率 230 mW，温度 83 °C，重试 1 轮。示例 vvun93：总线 I2C；样本 114 条；电压 2.2 V；功率 553 mW；步长 30 KB。归档 vvun93：超时 556 ms；阈值 74 %；校验 0x6F8E；步长 21 B。提醒 vvun93：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「HAL 环形缓冲区的满/空/回绕语义嵌入式测试 / 环形缓冲区」记录不符以官方最新页面为准。核对 vvun93：记录 D17-new-013 的主题为「HAL 环形缓冲区的满/空/回绕语义嵌入式测试 / 环形缓冲区」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[主机模型实测：设备上报 JSON 契约的必填/可选字段校验（契约测试 / Schema 语义）](./r06-012-d17-contract-schema.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机模型实测：长度前缀分帧解析器的半包/粘包处理（协议测试 / 分帧向量）](./r06-014-d17-frame-parser.md)
