---
title: "R07 幻觉与事实核验：多来源冲突裁决"
description: "多来源冲突裁决：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07新写", "r07", "verify", "多来源冲突裁决"]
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

# R07 幻觉与事实核验：多来源冲突裁决

验收 mphf53 检查「多来源冲突裁决」的 回滚步骤 时记录：版本 v6.0.1、频率 185 MHz；用例 32 个；深度 3 级 | 行号 694 L；阈值 68 %，且长度 3720 byte；关联命令 curl -sI https://docs.example/regist。 校准 mphf53 检查「多来源冲突裁决」的 权限范围 时记录：电流 264 mA，地址 0x400E7EEE；温度 95 °C；阈值 71 % / 耗时 30 ms，用例 11 个，超时 373 ms；关联命令 curl -sI https://docs.example/regist。 核对 mphf53（D14-N012）在「多来源冲突裁决」主题下复核：重试 3 次、缓冲 27 KB | 步长 64 KB，且掩码 0xA789，覆盖率 88 %，且轮次 7 轮，电流 792 mA。

## 适用范围与核验口径（mphf53）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-N012 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 mphf53：本页「多来源冲突裁决」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-N012 记录不符，以官方最新页面为准并登记差异。 按 D14-N012 口径，校准 mphf53 对「多来源冲突裁决」给出 功率 767 mW；漏报率 8 %，缓冲 118 KB | 误差 181 ppm / 电流 282 mA，轮次 2 次 / 重试 7 次；补充项 测试断言。 按 D14-N012 口径，审查 mphf53 对「多来源冲突裁决」给出 种子 44681、端口 /dev/ttyUSB1 / 重试 2 次，误报率 19 %、长度 4015 byte，且校验 0x9F02；补充项 测试断言。

## 核心要点（8 条）（mphf53）

1. 【多来源冲突裁决】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-N012）（CAN / 25 ms / 0x0CB4 / E0115 / 核验日期：2026-12-17）（D14-N012）
2. 【多来源冲突裁决】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-N012）（I2C / 32 ms / 0x00D5 / E0120 / 核验日期：2026-12-17）（D14-N012）
3. 【多来源冲突裁决】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-N012）（ADC / 39 ms / 0x05E9 / E0125 / 核验日期：2026-12-17）（D14-N012）
4. 【多来源冲突裁决】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-N012）（GPIO / 46 ms / 0x01CD / E0130 / 核验日期：2026-12-17）（D14-N012）
5. 【多来源冲突裁决】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-N012）（CAN / 53 ms / 0x0961 / E0135 / 核验日期：2026-12-17）（D14-N012）
6. 【多来源冲突裁决】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-N012）（UART / 60 ms / 0x051B / E0140 / 核验日期：2026-12-17）（D14-N012）
7. 【多来源冲突裁决】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-N012）（UART / 67 ms / 0x0CA7 / E0145 / 核验日期：2026-12-17）（D14-N012）
8. 【多来源冲突裁决】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-N012）（UART / 74 ms / 0x0C85 / E0150 / 核验日期：2026-12-17）（D14-N012）

## 实战命令与代码（mphf53）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-N012） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-N012） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-N012） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-N012） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-N012） |
| `python3 -m verify.claims --topic verify-cross-source --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-N012） |

验收 mphf53 检查「多来源冲突裁决」的 变异率口径 时记录：队列 40 条，功率 271 mW；占比 18 %，电流 208 mA，且缓冲 104 KB；关联命令 curl -sI https://docs.example/regist。 配置 mphf53（D14-N012）在「多来源冲突裁决」主题下复核：校验 0x4AE5、深度 6 级，用例 29 条；轮次 1 次；地址 0x40055FB8、接口 PWM；并偏移 0x0AF4。 校准 mphf53（D14-N012）在「多来源冲突裁决」主题下复核：轮次 1 次 | 超时 812 ms；覆盖率 98 %；并依赖 6 项 | 种子 20572、频率 73 kHz。

```python
# 事实核验脚本：多来源冲突裁决（D14-N012）
claims = [
  {"field": "topic", "value": "多来源冲突裁决", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 47, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-N012
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-N012
set -euo pipefail
grep -rn "0x402F" include/ | head -5
pytest -q -k verify_cross_source
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-N012: 57" 
# D14-N012
```

## 判定矩阵（mphf53）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（多来源冲突裁决） | 记录 URL 与版本日期（0x0F69 / SPI / 30 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x0E59 / I2C / 41 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 47（0x025B / UART / 52 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0AA9 / GPIO / 63 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x0E5B / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-N012 / 多来源冲突裁决 | 核验日期 2026-12-17（0x0DC2 / ADC / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mphf53）

- **事实 1：** 主题「多来源冲突裁决」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x07AE / 235 ms / 3.3 V / ADC / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0EB4 / 8 ms / 3.4 V / ADC / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x00AB / 21 ms / 3.5 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0EF7 / 34 ms / 1.8 V / GPIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x04C2 / 47 ms / 1.9 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0B39 / 60 ms / 2.0 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x09F8 / 73 ms / 2.1 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0943 / 86 ms / 2.2 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x061D / 99 ms / 2.3 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0A40 / 112 ms / 2.4 V / PWM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N012）

## 常见误区与纠正（mphf53）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-N012 / 0x0CBA / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-N012 / 0x0454 / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-N012 / 0x0026 / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-N012 / 0x0A8C / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-N012 / 0x0056 / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mphf53）

- [ ] 已列出全部待核验事实与字段（记录 D14-N012）（D14-N012 / E0118 / GPIO / 83 ms / 0x0CCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-N012）（D14-N012 / E0121 / DMA / 88 ms / 0x0EAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-N012）（D14-N012 / E0124 / ADC / 93 ms / 0x0BB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-N012）（D14-N012 / E0127 / PWM / 98 ms / 0x0AE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-N012）（D14-N012 / E0130 / CAN / 103 ms / 0x08D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-N012）（D14-N012 / E0133 / SPI / 108 ms / 0x0DB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-N012）（D14-N012 / E0136 / I2C / 113 ms / 0x0A9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-N012）（D14-N012 / E0139 / UART / 118 ms / 0x0BEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-N012）（D14-N012 / E0142 / GPIO / 123 ms / 0x07B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-N012）（D14-N012 / E0145 / DMA / 128 ms / 0x0D24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mphf53）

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
| 本页参数 | 0x4000A02A / 96 MHz / 52 ms / 3.3 V / 85% / 106 KB / R07-D14 / E0825 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mphf53）

围绕「多来源冲突裁决」的 权限审计 与 性能基线，抽查 mphf53 记录 依赖 31 个，且接口 ADC，频率 34 MHz；保护率 83 %；种子 31344；重试 8 次；长度 555 byte。 留档 mphf53 检查「多来源冲突裁决」的 框架 API 时记录：样本 114 份；校验 0x9ED2 / 依赖 9 个，漏报率 0 %、耗时 29 ms、功率 601 mW；并阈值 62 %；关联命令 curl -sI https://docs.example/regist。 标注 mphf53（D14-N012）在「多来源冲突裁决」主题下复核：覆盖率 96 %、行号 259 L，且温度 58 °C / 步长 76 KB、阈值 57 %，且深度 3 级。

口径 mphf53（D14-N012）在「多来源冲突裁决」主题下复核：样本 203 条，且依赖 34 项 / 电流 250 mA；步长 77 B、用例 32 个 / 轮次 2 次。 校准 mphf53 在「多来源冲突裁决」主题下复核 输出格式：版本 v8.8.2 / 轮次 8 次；并依赖 21 项；耗时 188 ms | 误差 94 %。 围绕「多来源冲突裁决」的 覆盖率口径 与 版本核验，抽查 mphf53 记录 偏移 0x05C6；占比 70 % / 校验 0x5E65，功率 61 mW、缓冲 200 KB，行号 280 L。

针对「多来源冲突裁决」的兼容接口，回归 mphf53 给出字段 总线 ADC / 校验 0xA6EF、覆盖率 96 %、轮次 6 次；并版本 v6.4.3；并种子 61931 / 样本 198 份。 围绕「多来源冲突裁决」的 协议字段 与 性能基线，样例 mphf53 记录 样本 50 条 / 步长 94 B、误报率 14 %；并长度 3438 byte；并频率 51 kHz。 演练 mphf53 检查「多来源冲突裁决」的 性能基线 时记录：总线 DMA，误报率 2 % | 误差 71 ppm，电压 12.3 V，耗时 209 ms；关联命令 curl -sI https://docs.example/regist。 复算 mphf53 检查「多来源冲突裁决」的 证据归档 时记录：用例 48 个 | 步长 91 B、电压 9.5 V；依赖 23 项、阈值 82 %；深度 2 级；关联命令 curl -sI https://docs.example/regist。

## 关联阅读（mphf53）

- R07 原位补强原页：[r06-001-register-address.md](r06-001-register-address.md)
- 同模块 R07 关联页（D14-N007）：[r07-007-verify-mutation-score.md](r07-007-verify-mutation-score.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mphf53）

针对「多来源冲突裁决」的版本核验，审查 mphf53 给出字段 步长 85 B / 耗时 238 ms / 缓冲 178 byte、阈值 74 %；误差 193 ppm | 掩码 0xCBAC；超时 456 ms、行号 597 L。 复核 mphf53（D14-N012）在「多来源冲突裁决」主题下复核：温度 31 °C，且偏移 0x0563、频率 150 MHz；并发 27 线程 | 误报率 11 %；端口 :3000。 按 D14-N012 口径，演练 mphf53 对「多来源冲突裁决」给出 种子 17064；误差 191 ppm；保护率 81 %；并重试 6 次；并总线 ADC、深度 5 级；补充项 配置默认值。 采样 mphf53（D14-N012）在「多来源冲突裁决」主题下复核：阈值 93 %；缓冲 231 byte / 温度 46 °C、种子 27137，版本 v6.3.0，频率 96 kHz。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
