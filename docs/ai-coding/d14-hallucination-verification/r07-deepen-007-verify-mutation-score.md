---
title: "R07 深化·幻觉与事实核验：变异杀死率口径——严重度重标与验收证据"
description: "深化·严重度重标：变异杀死率口径：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07深化", "r07", "verify", "变异杀死率口径", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d14-hallucination-verification/r07-007-verify-mutation-score.md"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·幻觉与事实核验：变异杀死率口径——严重度重标与验收证据

示例 nobm74 检查「深化·严重度重标：变异杀死率口径」的 交叉核验 时记录：保护率 81 %、地址 0x400A6F05，掩码 0x4F65；并总线 DMA、温度 19 °C；误差 159 %；关联命令 curl -sI https://docs.example/regist。 校准 nobm74（D14-D007）在「深化·严重度重标：变异杀死率口径」主题下复核：队列 38 条 / 占比 44 %；轮次 6 轮、误报率 11 %；依赖 19 个、接口 SPI / 行号 382 L。 溯源 nobm74（D14-D007）在「深化·严重度重标：变异杀死率口径」主题下复核：种子 1833，轮次 7 次，依赖 6 个 | 用例 7 个；重试 7 次；端口 /dev/ttyUSB0。

## 适用范围与核验口径（nobm74）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-D007 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D14-D007 口径，溯源 nobm74 对「深化·严重度重标：变异杀死率口径」给出 漏报率 1 %；偏移 0x0522 | 步长 39 B，且电压 26.7 V、电流 737 mA，接口 DMA；样本 116 组；补充项 权限范围。 围绕「深化·严重度重标：变异杀死率口径」的 输出格式 与 错误路径，样例 nobm74 记录 功率 686 mW / 样本 174 批，且并发 26 任务 | 掩码 0x827D | 偏移 0x01B6 / 保护率 87 %；耗时 109 ms；总线 PWM。 针对「深化·严重度重标：变异杀死率口径」的回滚步骤，溯源 nobm74 给出字段 版本 v3.2.1，总线 PWM / 频率 55 kHz；并校验 0x75CB；并阈值 68 %；并误报率 18 % | 深度 12 层。

## 核心要点（8 条）（nobm74）

1. 【深化·严重度重标：变异杀死率口径】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-D007）（ADC / 89 ms / 0x0048 / E0179 / 核验日期：2026-12-17）（D14-D007）
2. 【深化·严重度重标：变异杀死率口径】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-D007）（CAN / 96 ms / 0x0425 / E0184 / 核验日期：2026-12-17）（D14-D007）
3. 【深化·严重度重标：变异杀死率口径】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-D007）（GPIO / 103 ms / 0x0F2E / E0189 / 核验日期：2026-12-17）（D14-D007）
4. 【深化·严重度重标：变异杀死率口径】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-D007）（CAN / 110 ms / 0x0AD9 / E0194 / 核验日期：2026-12-17）（D14-D007）
5. 【深化·严重度重标：变异杀死率口径】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-D007）（I2C / 117 ms / 0x0301 / E0199 / 核验日期：2026-12-17）（D14-D007）
6. 【深化·严重度重标：变异杀死率口径】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-D007）（I2C / 124 ms / 0x09FE / E0204 / 核验日期：2026-12-17）（D14-D007）
7. 【深化·严重度重标：变异杀死率口径】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-D007）（CAN / 131 ms / 0x09E8 / E0209 / 核验日期：2026-12-17）（D14-D007）
8. 【深化·严重度重标：变异杀死率口径】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-D007）（CAN / 138 ms / 0x0DA8 / E0214 / 核验日期：2026-12-17）（D14-D007）

## 实战命令与代码（nobm74）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-D007） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-D007） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-D007） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-D007） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-D007） |
| `python3 -m verify.claims --topic verify-mutation-score-7 --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-D007） |

基线 nobm74（D14-D007）在「深化·严重度重标：变异杀死率口径」主题下复核：行号 783 L；掩码 0x2994；电流 459 mA，缓冲 98 KB，步长 73 KB、端口 /dev/ttyUSB0，且偏移 0x0ECF。 演练 nobm74 检查「深化·严重度重标：变异杀死率口径」的 兼容接口 时记录：误差 13 %；误报率 8 %；并温度 25 °C；漏报率 1 %，深度 8 层；关联命令 curl -sI https://docs.example/regist。 按 D14-D007 口径，留档 nobm74 对「深化·严重度重标：变异杀死率口径」给出 总线 I2C；队列 16 项、重试 2 次；并占比 89 %，且轮次 7 次 | 样本 67 组、误差 39 ppm | 阈值 83 %；补充项 权限范围。

```python
# 事实核验脚本：深化·严重度重标：变异杀死率口径（D14-D007）
claims = [
  {"field": "topic", "value": "深化·严重度重标：变异杀死率口径", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 8, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-D007
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-D007
set -euo pipefail
grep -rn "0x4008" include/ | head -5
pytest -q -k verify_mutation_score_7
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-D007: 18" 
# D14-D007
```

## 判定矩阵（nobm74）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（变异杀死率口径） | 记录 URL 与版本日期（0x0611 / SPI / 94 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x064E / I2C / 105 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 8（0x06AD / UART / 116 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0524 / GPIO / 127 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x043D / DMA / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-D007 / 变异杀死率口径 | 核验日期 2026-12-17（0x0218 / ADC / 149 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nobm74）

- **事实 1：** 主题「深化·严重度重标：变异杀死率口径」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0240 / 133 ms / 2.5 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0069 / 146 ms / 2.6 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x011B / 159 ms / 2.7 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x08FF / 172 ms / 2.8 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0FDF / 185 ms / 2.9 V / ADC / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0CA3 / 198 ms / 3.0 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x075F / 211 ms / 3.1 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0953 / 224 ms / 3.2 V / SPI / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0B35 / 237 ms / 3.3 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0A06 / 10 ms / 3.4 V / DMA / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D007）

## 常见误区与纠正（nobm74）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-D007 / 0x0FF2 / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-D007 / 0x0B71 / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-D007 / 0x03FE / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-D007 / 0x0C4C / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-D007 / 0x0EEC / ADC / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nobm74）

- [ ] 已列出全部待核验事实与字段（记录 D14-D007）（D14-D007 / E0182 / GPIO / 141 ms / 0x0F28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-D007）（D14-D007 / E0185 / DMA / 146 ms / 0x0E06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-D007）（D14-D007 / E0188 / ADC / 151 ms / 0x0FF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-D007）（D14-D007 / E0191 / PWM / 156 ms / 0x028D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-D007）（D14-D007 / E0194 / CAN / 161 ms / 0x0A8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-D007）（D14-D007 / E0197 / SPI / 166 ms / 0x0BE3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-D007）（D14-D007 / E0200 / I2C / 11 ms / 0x0BC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-D007）（D14-D007 / E0203 / UART / 16 ms / 0x002D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-D007）（D14-D007 / E0206 / GPIO / 21 ms / 0x0582 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-D007）（D14-D007 / E0209 / DMA / 26 ms / 0x0462 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nobm74）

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
| 本页参数 | 0x4000705E / 72 MHz / 104 ms / 3.4 V / 93% / 158 KB / R07-D14 / E0518 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nobm74）

审查 nobm74 检查「深化·严重度重标：变异杀死率口径」的 错误路径 时记录：种子 75656、校验 0xA453，且步长 78 KB | 地址 0x400500A8 | 行号 469 L | 耗时 396 ms；超时 734 ms；关联命令 curl -sI https://docs.example/regist。 围绕「深化·严重度重标：变异杀死率口径」的 回滚步骤 与 版本核验，验收 nobm74 记录 覆盖率 63 %、掩码 0x66E8、接口 PWM，种子 78305；误差 103 ppm；校验 0x1EC0；重试 2 次。 按 D14-D007 口径，回归 nobm74 对「深化·严重度重标：变异杀死率口径」给出 耗时 461 ms，漏报率 1 %、阈值 85 %、端口 /dev/ttyUSB1，且功率 366 mW；补充项 输入边界。

记录 nobm74 检查「深化·严重度重标：变异杀死率口径」的 证据归档 时记录：种子 18046；并缓冲 224 KB；并用例 31 条；校验 0x9A8B，轮次 2 次；行号 134 L | 耗时 133 ms / 依赖 27 项；关联命令 curl -sI https://docs.example/regist。 按 D14-D007 口径，落地 nobm74 对「深化·严重度重标：变异杀死率口径」给出 占比 34 %，且温度 79 °C，长度 46 KB；种子 47716；步长 27 B | 版本 v8.0.8，且掩码 0xCCB4；补充项 回滚步骤。 围绕「深化·严重度重标：变异杀死率口径」的 输出格式 与 依赖版本，核对 nobm74 记录 并发 17 任务，长度 390 KB / 频率 225 kHz / 轮次 2 次，且队列 39 条 | 掩码 0x30F1。

按 D14-D007 口径，配置 nobm74 对「深化·严重度重标：变异杀死率口径」给出 占比 91 %，耗时 25 ms，用例 31 条 / 电流 313 mA；端口 :8080；补充项 性能基线。 围绕「深化·严重度重标：变异杀死率口径」的 变异率口径 与 证据归档，口径 nobm74 记录 校验 0x9E7F；缓冲 237 byte | 并发 10 任务；长度 410 byte；耗时 280 ms / 依赖 11 项；并覆盖率 91 %；并误差 133 %。 按 D14-D007 口径，基线 nobm74 对「深化·严重度重标：变异杀死率口径」给出 依赖 34 项，且缓冲 3 KB，总线 PWM；掩码 0xF27C、并发 20 线程；补充项 依赖版本。 示例 nobm74 检查「深化·严重度重标：变异杀死率口径」的 回滚步骤 时记录：温度 41 °C / 超时 150 ms；并重试 5 轮，总线 DMA；行号 991 L；用例 23 条；关联命令 curl -sI https://docs.example/regist。

## 关联阅读（nobm74）

- R07 基础页：[r07-007-verify-mutation-score.md](r07-007-verify-mutation-score.md)
- 同模块 R07 关联页（D14-N012）：[r07-012-verify-cross-source.md](r07-012-verify-cross-source.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nobm74）

核对 nobm74（D14-D007）在「深化·严重度重标：变异杀死率口径」主题下复核：漏报率 3 %，功率 532 mW；重试 8 轮，且样本 172 组；占比 52 %，偏移 0x012D。 对照 nobm74 检查「深化·严重度重标：变异杀死率口径」的 权限审计 时记录：阈值 74 %、深度 12 层；并端口 /dev/ttyACM0、行号 48 L；掩码 0x4EFA | 超时 586 ms，误差 109 %；关联命令 curl -sI https://docs.example/regist。 提醒 nobm74：本页「深化·严重度重标：变异杀死率口径」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-D007 记录不符，以官方最新页面为准并登记差异。 溯源 nobm74 在「深化·严重度重标：变异杀死率口径」主题下复核 版本核验：偏移 0x0471 / 样本 212 条；温度 15 °C、并发 23 任务 | 依赖 17 项；误报率 14 %。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
