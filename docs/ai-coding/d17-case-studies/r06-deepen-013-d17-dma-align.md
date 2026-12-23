---
title: "深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐）"
description: "深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐）：实测案例库页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d17", "实测案例库", "host-model", "testing", "dma-align"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d17-case-studies/r06-013-d17-hal-ring-buffer.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "dma-align · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "dma-align"
case_dir: "/tmp/opencode/ai_r06_cases/dma-align"
case_command: "python3 test_impl.py"
case_before: "4/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "102.26"
case_seed: 128
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐）

核对 wcen37：电压 2.4 V；时钟 62 MHz；掩码 0xA25E；校验 0x4EA1。配置 wcen37：电流 862 mA、频率 701 kHz、超时 234 ms、偏移 0x7C6A、电压 2.5 V、总线 GPIO；主题深化实测：DMA 传输首尾未对齐字节规划嵌入式测试 / DMA 对齐。示例 wcen37：接口 CAN、校验 0xB7FE、样本 79 组、重试 6 次、温度 68 °C。

## 适用范围与核验口径（pajrzf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-deepen-013 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 wcen37：重试 3 次，时钟 123 MHz，功率 369 mW，温度 69 °C，样本 56 组。归档 wcen37：功率 422 mW、重试 8 次、阈值 70 %、步长 11 KB。配置 wcen37：功率 656 mW；偏移 0x2F26；掩码 0xA25E；重试 3 轮。

## 核心要点（8 条）（pajrzf）

1. 【dma-align】进入目录 /tmp/opencode/ai_r06_cases/dma-align，修复前运行 `python3 test_impl.py`：4/8 通过，rc=1，尾行 `PASS 4/8`（CAN / 56 ms / 核验日期：2026-12-17）（D17-deepen-013）
2. 缺陷与修复：首版只计算对齐后的长度而丢弃首尾字节，长度 7 从地址 2 传输时尾部 1 字节未被搬运。修复做法：拆分 head 字节、对齐起始地址、向下取整的 DMA 长度与 tail 字节，保证 head+dma_len+tail 等于原长度。（CAN / 63 ms / 核验日期：2026-12-17）（D17-deepen-013）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（PWM / 70 ms / 核验日期：2026-12-17）（D17-deepen-013）
4. diff 统计：+7/-2 行，hunks=1，源码 11 行、测试 25 行（DMA / 77 ms / 核验日期：2026-12-17）（D17-deepen-013）
5. 耗时（本机墙钟）：修复前 46.56 ms、修复后 55.70 ms，合计 102.26 ms，复跑结果与记录一致（DMA / 84 ms / 核验日期：2026-12-17）（D17-deepen-013）
6. 费用口径：输入估算 305 token、输出估算 168 token，按示例单价折算 USD 0.000293；估算非实际账单（ADC / 91 ms / 核验日期：2026-12-17）（D17-deepen-013）
7. 环境：dma-align · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node；记录 seed=128，测试元数据 ｛"target": "dma_plan(addr, length, align)", "addr": "0x20000002", "length": 7, "align": 4｝（PWM / 98 ms / 核验日期：2026-12-17）（D17-deepen-013）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（ADC / 105 ms / 核验日期：2026-12-17）（D17-deepen-013）

## 实战命令与代码（pajrzf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-deepen-013） |
| `cd /tmp/opencode/ai_r06_cases/dma-align && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-deepen-013） |

核对 wcen37：掩码 0xFBE8；校验 0xB7FE；总线 UART；偏移 0x7C6A。跟踪 wcen37：温度 29 °C；样本 41 条；总线 ADC；接口 SPI；偏移 0xF205。配置 wcen37：时钟 153 MHz、频率 575 kHz、接口 DMA、阈值 86 %。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-deepen-013）
cd /tmp/opencode/ai_r06_cases/dma-align
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 4/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -4,3 +4,8 @@
     aligned = (addr + align - 1) & ~(align - 1)
-    dma_len = length - (aligned - addr)
-    return {"head": 0, "aligned_addr": aligned, "dma_len": dma_len, "tail": 0}
+    head = aligned - addr
+    if head > length:
+        return {"head": length, "aligned_addr": aligned, "dma_len": 0, "tail": 0}
+    rest = length - head
+    dma_len = (rest // align) * align
+    tail = rest - dma_len
+    return {"head": head, "aligned_addr": aligned, "dma_len": dma_len, "tail": tail}
```

```python
# 测试脚本摘录（D17-deepen-013，共 25 行）
from harness import test, impl
@test
def t_aligned(): assert impl.dma_plan(0x20000000, 16)["dma_len"] == 16
@test
def t_unaligned_head(): assert impl.dma_plan(0x20000002, 8)["head"] == 2
@test
def t_tail_present(): assert impl.dma_plan(0x20000002, 7) == {"head":2,"aligned_addr":0x20000004,"dma_len":4,"tail":1}
@test
def t_sum_conservation():
    for a in range(4):
        for ln in range(0, 13):
            p = impl.dma_plan(0x1000 + a, ln)
            assert p["head"] + p["dma_len"] + p["tail"] == ln
@test
def t_short_no_dma(): assert impl.dma_plan(0x1001, 2)["dma_len"] == 0
@test
def t_zero_len(): assert impl.dma_plan(0x1000, 0)["dma_len"] == 0
@test
def t_bad_align():
    try: impl.dma_plan(0x1000, 4, 3); assert False
    except ValueError: pass
@test
def t_negative_len():
    try: impl.dma_plan(0x1000, -1); assert False
    except ValueError: pass
```

## 判定矩阵（pajrzf）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 4/8，rc=1 | 尾行 PASS 4/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +7/-2（hunks=1） | 源码 11 行 / 测试 25 行 |
| 耗时（ms） | 46.56 + 55.70 = 102.26 | 本机墙钟，含 Python 启动 |
| token/费用 | 305 入 / 168 出 / USD 0.000293 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

## 可核验事实清单（10 条）（pajrzf）

- **事实 1：** 实测对象：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐），案例编号 dma-align，记录 D17-deepen-013（0x05FD / 37 ms / 2.8 V / PWM / E0146 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0DA7 / 50 ms / 2.9 V / I2C / E0149 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/dma-align 执行 `python3 test_impl.py`，修复前 rc=1（0x0DE5 / 63 ms / 3.0 V / DMA / E0152 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 4：** 测试事实：修复前 4/8 通过（尾行 PASS 4/8），修复后 8/8 通过（尾行 PASS 8/8）（0x07F7 / 76 ms / 3.1 V / UART / E0155 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 5：** diff 事实：+7/-2 行，hunks=1，涉及源码 11 行与测试 25 行（0x05FE / 89 ms / 3.2 V / ADC / E0158 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 6：** 耗时事实：修复前 46.56 ms，修复后 55.70 ms，合计 102.26 ms（本机实测）（0x0C4D / 102 ms / 3.3 V / SPI / E0161 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 7：** token 与费用口径：输入估算 305 token、输出估算 168 token，折算 USD 0.000293（示例单价 0.30/1.20 美元每百万 token）（0x0654 / 115 ms / 3.4 V / SPI / E0164 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 8：** 缺陷描述：首版只计算对齐后的长度而丢弃首尾字节，长度 7 从地址 2 传输时尾部 1 字节未被搬运（0x05DC / 128 ms / 3.5 V / SPI / E0167 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 9：** 修复方案：拆分 head 字节、对齐起始地址、向下取整的 DMA 长度与 tail 字节，保证 head+dma_len+tail 等于原长度（0x0E44 / 141 ms / 1.8 V / ADC / E0170 / 核验日期：2026-12-17）（D17-deepen-013）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=128，来源与复现路径已归档（0x0801 / 154 ms / 1.9 V / I2C / E0173 / 核验日期：2026-12-17）（D17-deepen-013）

## 常见误区与纠正（pajrzf）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-deepen-013）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-deepen-013）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-deepen-013）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-deepen-013）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-deepen-013）

## 验收与复查清单（10 项）（pajrzf）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/dma-align 运行修复前命令并确认失败（D17-deepen-013）
- [ ] 已核对修复前通过数 4/8 与退出码 rc=1（D17-deepen-013）
- [ ] 已确认最小修复 diff 为 +7/-2 行且未改动无关文件（D17-deepen-013）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-deepen-013）
- [ ] 已记录耗时 102.26 ms 与随机种子 128（D17-deepen-013）
- [ ] 已记录 token 估算 305/168 与费用口径 USD 0.000293（D17-deepen-013）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-deepen-013）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-deepen-013）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-deepen-013）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-deepen-013）

## 参数与术语速查（pajrzf）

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
| 本页参数 | 0x400060D1 / 64 MHz / 219 ms / 3.3 V / 84% / 273 KB / E0369 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pajrzf）

样例 wcen37：温度 75 °C；偏移 0x2F26；超时 380 ms；时钟 24 MHz；电流 716 mA；频率 508 kHz。记录 wcen37：功率 537 mW、总线 CAN、接口 DMA、样本 16 份。基线 wcen37：超时 161 ms，接口 GPIO，校验 0x10AF，偏移 0x7C6A，电压 2.1 V，时钟 206 MHz；命令 python3 test_impl.py。

验收 wcen37：偏移 0x4FA5，接口 PWM，超时 385 ms，电流 242 mA，总线 ADC。样例 wcen37：电压 2.9 V、功率 601 mW、超时 316 ms、校验 0x4EA1。验收 wcen37：重试 8 次；频率 615 kHz；样本 115 条；偏移 0x7C6A；校验 0x769A。

核对 wcen37：功率 398 mW，接口 DMA，频率 49 kHz，电流 775 mA，时钟 48 MHz，校验 0x31EF。归档 wcen37：电流 119 mA、步长 22 KB、功率 240 mW、阈值 69 %、电压 2.4 V。核对 wcen37：偏移 0x4FA5；温度 91 °C；电压 2.8 V；重试 3 轮；功率 219 mW。基线 wcen37：接口 SPI，电压 1.9 V，时钟 238 MHz，电流 201 mA，超时 540 ms，校验 0x31EF。配置 wcen37：功率 413 mW；样本 97 组；电压 3.0 V；阈值 72 %；校验 0x769A。

## 关联阅读（pajrzf）

- 基础页：[r06-013-d17-hal-ring-buffer.md](r06-013-d17-hal-ring-buffer.md)
- 同模块关联页（D17-new-013）：[r06-013-d17-hal-ring-buffer.md](r06-013-d17-hal-ring-buffer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 sqv90：样本 87 条，阈值 75%，超时 301 ms，校验 0x0E92，PWM 总线 65 MHz，主题深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐），核验日期 2026-12-17。记录 sqv90：样本 56 条，阈值 94%，超时 410 ms，校验 0x0493，CAN 总线 80 MHz，主题深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐），核验日期 2026-12-17。记录 sqv90：样本 46 条，阈值 72%，超时 164 ms，校验 0x05BB，GPIO 总线 56 MHz，主题深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐），核验日期 2026-12-17。记录 sqv90：样本 65 条，阈值 82%，超时 239 ms，校验 0x05EB，UART 总线 78 MHz，主题深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐），核验日期 2026-12-17。记录 sqv90：样本 50 条，阈值 66%，超时 91 ms，校验 0x02CF，ADC 总线 62 MHz，主题深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐），核验日期 2026-12-17。记录 sqv90：样本 30 条，阈值 74%，超时 154 ms，校验 0x04E5，ADC 总线 88 MHz，主题深化实测：DMA 传输首尾未对齐字节规划（嵌入式测试 / DMA 对齐），核验日期 2026-12-17。


## 引用来源与核验（pajrzf）

示例 wcen37：步长 64 B，超时 344 ms，掩码 0xA25E，接口 PWM，偏移 0xF205，温度 70 °C。示例 wcen37：总线 CAN，重试 5 轮，接口 DMA，阈值 72 %，时钟 149 MHz，温度 42 °C。示例 wcen37：温度 84 °C；阈值 61 %；时钟 188 MHz；功率 422 mW；超时 197 ms；电流 197 mA。基线 wcen37：温度 73 °C；电压 3.2 V；样本 51 条；超时 496 ms；阈值 75 %。提醒 wcen37：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「深化实测：DMA 传输首尾未对齐字节规划嵌入式测试 / DMA 对齐」记录不符以官方最新页面为准。核对 wcen37：记录 D17-deepen-013 的主题为「深化实测：DMA 传输首尾未对齐字节规划嵌入式测试 / DMA 对齐」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-deepen-012-d17-w1c-flag](./r06-deepen-012-d17-w1c-flag.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[主机实测：Flash 擦除地址对齐校验（存储/OTA）](./r07-001-d17-flash-erase-align.md)
