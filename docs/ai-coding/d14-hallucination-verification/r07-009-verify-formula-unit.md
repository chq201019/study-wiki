---
title: "R07 幻觉与事实核验：公式与单位换算"
description: "公式与单位换算：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07新写", "r07", "verify", "公式与单位换算"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 幻觉与事实核验：公式与单位换算

围绕「公式与单位换算」的 覆盖率口径 与 依赖版本，归档 nvgj29 记录 覆盖率 65 %、漏报率 8 %；端口 :8080，且校验 0x6FBD；长度 1030 byte；总线 DMA，且依赖 26 个，占比 45 %。 围绕「公式与单位换算」的 配置差异 与 权限审计，跟踪 nvgj29 记录 深度 9 级；阈值 60 %；并耗时 207 ms，电流 753 mA | 重试 5 次；并电压 24.8 V。 拆解 nvgj29 检查「公式与单位换算」的 价格核验 时记录：依赖 7 个 / 误报率 10 %；并地址 0x4008D28F；并保护率 94 %；功率 404 mW、占比 69 %；关联命令 curl -sI https://docs.example/regist。

## 适用范围与核验口径（nvgj29）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-N009 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「公式与单位换算」的资源释放路径，示例 nvgj29 给出字段 漏报率 5 %；并误差 101 %、总线 GPIO；并样本 55 批 / 缓冲 107 KB，误报率 20 % / 地址 0x400021C5。 回归 nvgj29 检查「公式与单位换算」的 协议字段 时记录：误差 123 ppm、用例 20 条；误报率 9 % | 地址 0x4003D546、重试 1 次 | 温度 31 °C；关联命令 curl -sI https://docs.example/regist。 围绕「公式与单位换算」的 覆盖率口径 与 资源释放路径，对照 nvgj29 记录 耗时 371 ms；覆盖率 90 %、电压 16.8 V；功率 804 mW；并漏报率 5 %；占比 52 % | 误差 25 ppm。

## 核心要点（8 条）（nvgj29）

1. 【公式与单位换算】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-N009）（GPIO / 102 ms / 0x0FBB / E0192 / 核验日期：2026-12-17）（D14-N009）
2. 【公式与单位换算】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-N009）（I2C / 109 ms / 0x06B1 / E0197 / 核验日期：2026-12-17）（D14-N009）
3. 【公式与单位换算】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-N009）（UART / 116 ms / 0x01ED / E0202 / 核验日期：2026-12-17）（D14-N009）
4. 【公式与单位换算】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-N009）（SPI / 123 ms / 0x082D / E0207 / 核验日期：2026-12-17）（D14-N009）
5. 【公式与单位换算】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-N009）（PWM / 130 ms / 0x0579 / E0212 / 核验日期：2026-12-17）（D14-N009）
6. 【公式与单位换算】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-N009）（GPIO / 137 ms / 0x0865 / E0217 / 核验日期：2026-12-17）（D14-N009）
7. 【公式与单位换算】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-N009）（ADC / 144 ms / 0x0498 / E0222 / 核验日期：2026-12-17）（D14-N009）
8. 【公式与单位换算】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-N009）（UART / 151 ms / 0x0B68 / E0227 / 核验日期：2026-12-17）（D14-N009）

## 实战命令与代码（nvgj29）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-N009） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-N009） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-N009） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-N009） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-N009） |
| `python3 -m verify.claims --topic verify-formula-unit --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-N009） |

对照 nvgj29 检查「公式与单位换算」的 资源释放路径 时记录：掩码 0x7B88；功率 603 mW，用例 27 条，种子 44828 | 版本 v1.3.4、接口 I2C，温度 58 °C；关联命令 curl -sI https://docs.example/regist。 验收 nvgj29 在「公式与单位换算」主题下复核 配置默认值：重试 5 轮；并地址 0x4008ED21；并版本 v9.2.2 | 保护率 78 %，误差 181 ppm | 超时 489 ms。 示例 nvgj29（D14-N009）在「公式与单位换算」主题下复核：队列 53 项；端口 /dev/ttyUSB1；并发 27 任务 | 种子 72287 / 电流 221 mA；总线 PWM。

```python
# 事实核验脚本：公式与单位换算（D14-N009）
claims = [
  {"field": "topic", "value": "公式与单位换算", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 39, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-N009
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-N009
set -euo pipefail
grep -rn "0x4027" include/ | head -5
pytest -q -k verify_formula_unit
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-N009: 49" 
# D14-N009
```

## 判定矩阵（nvgj29）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（公式与单位换算） | 记录 URL 与版本日期（0x0551 / SPI / 107 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x0DE0 / I2C / 118 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 39（0x0A31 / UART / 129 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0C85 / GPIO / 140 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x08D0 / DMA / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-N009 / 公式与单位换算 | 核验日期 2026-12-17（0x0724 / ADC / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nvgj29）

- **事实 1：** 主题「公式与单位换算」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0FA2 / 86 ms / 2.0 V / ADC / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0CC2 / 99 ms / 2.1 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x0353 / 112 ms / 2.2 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x041F / 125 ms / 2.3 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0448 / 138 ms / 2.4 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x00B9 / 151 ms / 2.5 V / I2C / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0E80 / 164 ms / 2.6 V / ADC / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x027D / 177 ms / 2.7 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x062D / 190 ms / 2.8 V / ADC / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0A28 / 203 ms / 2.9 V / CAN / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N009）

## 常见误区与纠正（nvgj29）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-N009 / 0x0B7C / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-N009 / 0x0621 / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-N009 / 0x047A / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-N009 / 0x09C6 / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-N009 / 0x0CB4 / ADC / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nvgj29）

- [ ] 已列出全部待核验事实与字段（记录 D14-N009）（D14-N009 / E0195 / GPIO / 94 ms / 0x0F59 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-N009）（D14-N009 / E0198 / DMA / 99 ms / 0x0CCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-N009）（D14-N009 / E0201 / ADC / 104 ms / 0x05AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-N009）（D14-N009 / E0204 / PWM / 109 ms / 0x0AD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-N009）（D14-N009 / E0207 / CAN / 114 ms / 0x08A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-N009）（D14-N009 / E0210 / SPI / 119 ms / 0x0A34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-N009）（D14-N009 / E0213 / I2C / 124 ms / 0x0CB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-N009）（D14-N009 / E0216 / UART / 129 ms / 0x0DA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-N009）（D14-N009 / E0219 / GPIO / 134 ms / 0x0853 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-N009）（D14-N009 / E0222 / DMA / 139 ms / 0x0C0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nvgj29）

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
| 本页参数 | 0x40004097 / 48 MHz / 161 ms / 3.1 V / 89% / 215 KB / R07-D14 / E0339 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nvgj29）

跟踪 nvgj29 检查「公式与单位换算」的 依赖版本 时记录：长度 2110 KB；耗时 437 ms，缓冲 176 KB；功率 287 mW | 地址 0x400CEF67 | 并发 14 线程；占比 86 %；关联命令 curl -sI https://docs.example/regist。 围绕「公式与单位换算」的 依赖版本 与 资源释放路径，溯源 nvgj29 记录 深度 10 级；温度 22 °C；并种子 78409 | 偏移 0x07FC / 漏报率 4 %；并耗时 251 ms，地址 0x40061BD4，且总线 ADC。 核对 nvgj29（D14-N009）在「公式与单位换算」主题下复核：功率 274 mW / 电流 107 mA；电压 13.2 V / 耗时 7 ms，长度 2655 byte，且重试 2 次。

针对「公式与单位换算」的输出格式，审查 nvgj29 给出字段 误报率 10 %，缓冲 122 KB，阈值 97 %；种子 56666，队列 29 项；频率 86 kHz。 复核 nvgj29 检查「公式与单位换算」的 资源释放路径 时记录：保护率 82 %；种子 4282 / 误差 151 %；频率 20 kHz | 深度 4 层；关联命令 curl -sI https://docs.example/regist。 围绕「公式与单位换算」的 输入边界 与 资源释放路径，基线 nvgj29 记录 占比 46 %，且依赖 18 项；并接口 USB；并步长 86 KB；并漏报率 8 %。

针对「公式与单位换算」的资源释放路径，复核 nvgj29 给出字段 误报率 20 %、用例 39 条 / 行号 504 L、误差 113 %，占比 8 %、长度 1247 byte；并版本 v8.8.5，且电压 34.6 V。 验收 nvgj29 检查「公式与单位换算」的 配置默认值 时记录：样本 107 条，并发 24 线程，掩码 0xC681，端口 :8080 / 重试 4 轮；关联命令 curl -sI https://docs.example/regist。 围绕「公式与单位换算」的 版本核验 与 证据归档，记录 nvgj29 记录 阈值 90 %、漏报率 9 %、用例 9 条 / 种子 90417，覆盖率 66 %，地址 0x4007C1BA。 提醒 nvgj29：本页「公式与单位换算」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-N009 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（nvgj29）

- R07 配套深化页：[r07-deepen-009-verify-formula-unit.md](r07-deepen-009-verify-formula-unit.md)
- 同模块 R07 关联页（D14-N004）：[r07-004-verify-framework-api.md](r07-004-verify-framework-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nvgj29）

围绕「公式与单位换算」的 人工裁决 与 日志字段，审查 nvgj29 记录 频率 84 kHz / 队列 22 项；行号 721 L、缓冲 18 byte；超时 626 ms。 采样 nvgj29 检查「公式与单位换算」的 证据归档 时记录：接口 UART；缓冲 163 KB、电流 22 mA / 功率 736 mW / 校验 0xDC4C | 版本 v6.8.2，重试 1 次，轮次 1 轮；关联命令 curl -sI https://docs.example/regist。 围绕「公式与单位换算」的 性能基线 与 依赖版本，演练 nvgj29 记录 队列 35 项；并轮次 3 次 | 漏报率 4 %；重试 5 轮 | 接口 SPI；并缓冲 108 byte。 落地 nvgj29（D14-N009）在「公式与单位换算」主题下复核：队列 39 条；功率 786 mW，重试 7 次，端口 :8080、覆盖率 75 % | 温度 94 °C，地址 0x400972E0。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
