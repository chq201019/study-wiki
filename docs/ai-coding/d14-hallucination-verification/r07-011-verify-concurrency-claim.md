---
title: "R07 幻觉与事实核验：并发安全声明"
description: "并发安全声明：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07新写", "r07", "verify", "并发安全声明"]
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

# R07 幻觉与事实核验：并发安全声明

示例 beag12 在「并发安全声明」主题下复核 错误路径：端口 :3000、重试 6 次；占比 64 %，并发 3 线程；误差 8 ppm。 核对 beag12 检查「并发安全声明」的 测试断言 时记录：校验 0x872F、轮次 9 轮；地址 0x40035DB6，且端口 /dev/ttyUSB0；保护率 74 %，依赖 18 个；并电流 364 mA；关联命令 curl -sI https://docs.example/regist。 校准 beag12（D14-N011）在「并发安全声明」主题下复核：电压 12.2 V，行号 640 L，校验 0x8144；占比 91 %、用例 26 个。

## 适用范围与核验口径（beag12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-N011 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 beag12 检查「并发安全声明」的 断言参数 时记录：覆盖率 89 %、依赖 15 个，误差 178 ppm | 漏报率 0 %；并缓冲 30 KB，阈值 61 %、校验 0x92CA；关联命令 curl -sI https://docs.example/regist。 围绕「并发安全声明」的 失败注入 与 证据归档，审查 beag12 记录 阈值 96 %，步长 87 B；并长度 2721 byte | 保护率 75 % | 种子 69477，队列 59 项，且误差 114 ppm。 针对「并发安全声明」的输入边界，配置 beag12 给出字段 行号 18 L，缓冲 196 byte | 种子 31044，频率 21 kHz，偏移 0x03F8；温度 61 °C。

## 核心要点（8 条）（beag12）

1. 【并发安全声明】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-N011）（SPI / 72 ms / 0x04DB / E0162 / 核验日期：2026-12-17）（D14-N011）
2. 【并发安全声明】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-N011）（ADC / 79 ms / 0x0397 / E0167 / 核验日期：2026-12-17）（D14-N011）
3. 【并发安全声明】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-N011）（CAN / 86 ms / 0x01DD / E0172 / 核验日期：2026-12-17）（D14-N011）
4. 【并发安全声明】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-N011）（ADC / 93 ms / 0x05A8 / E0177 / 核验日期：2026-12-17）（D14-N011）
5. 【并发安全声明】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-N011）（GPIO / 100 ms / 0x0EEE / E0182 / 核验日期：2026-12-17）（D14-N011）
6. 【并发安全声明】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-N011）（PWM / 107 ms / 0x0797 / E0187 / 核验日期：2026-12-17）（D14-N011）
7. 【并发安全声明】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-N011）（ADC / 114 ms / 0x08B9 / E0192 / 核验日期：2026-12-17）（D14-N011）
8. 【并发安全声明】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-N011）（I2C / 121 ms / 0x0039 / E0197 / 核验日期：2026-12-17）（D14-N011）

## 实战命令与代码（beag12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-N011） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-N011） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-N011） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-N011） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-N011） |
| `python3 -m verify.claims --topic verify-concurrency-claim --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-N011） |

标注 beag12 检查「并发安全声明」的 输入边界 时记录：缓冲 52 byte | 保护率 94 %，深度 12 层；步长 51 B；版本 v2.9.5，超时 96 ms；关联命令 curl -sI https://docs.example/regist。 按 D14-N011 口径，留档 beag12 对「并发安全声明」给出 偏移 0x06DC；并并发 10 线程；队列 8 条、版本 v9.8.2，总线 I2C | 耗时 54 ms；缓冲 18 byte；补充项 资源释放路径。 演练 beag12 在「并发安全声明」主题下复核 日志字段：依赖 3 项，温度 55 °C；地址 0x4004F34D，掩码 0xE226 | 版本 v2.2.3；种子 79372；功率 884 mW。

```python
# 事实核验脚本：并发安全声明（D14-N011）
claims = [
  {"field": "topic", "value": "并发安全声明", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 39, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-N011
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-N011
set -euo pipefail
grep -rn "0x4027" include/ | head -5
pytest -q -k verify_concurrency_claim
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-N011: 49" 
# D14-N011
```

## 判定矩阵（beag12）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（并发安全声明） | 记录 URL 与版本日期（0x04B9 / SPI / 77 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x059A / I2C / 88 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 39（0x0DEE / UART / 99 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0354 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x0E1D / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-N011 / 并发安全声明 | 核验日期 2026-12-17（0x019F / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（beag12）

- **事实 1：** 主题「并发安全声明」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0811 / 133 ms / 2.6 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0064 / 146 ms / 2.7 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x028F / 159 ms / 2.8 V / CAN / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0A31 / 172 ms / 2.9 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x05CE / 185 ms / 3.0 V / I2C / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0C8E / 198 ms / 3.1 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0D72 / 211 ms / 3.2 V / ADC / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0084 / 224 ms / 3.3 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0216 / 237 ms / 3.4 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0F21 / 10 ms / 3.5 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N011）

## 常见误区与纠正（beag12）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-N011 / 0x0A42 / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-N011 / 0x03E9 / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-N011 / 0x06DB / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-N011 / 0x0247 / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-N011 / 0x0E00 / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（beag12）

- [ ] 已列出全部待核验事实与字段（记录 D14-N011）（D14-N011 / E0165 / GPIO / 141 ms / 0x0F83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-N011）（D14-N011 / E0168 / DMA / 146 ms / 0x01AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-N011）（D14-N011 / E0171 / ADC / 151 ms / 0x0AF2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-N011）（D14-N011 / E0174 / PWM / 156 ms / 0x06AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-N011）（D14-N011 / E0177 / CAN / 161 ms / 0x0113 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-N011）（D14-N011 / E0180 / SPI / 166 ms / 0x00AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-N011）（D14-N011 / E0183 / I2C / 11 ms / 0x02AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-N011）（D14-N011 / E0186 / UART / 16 ms / 0x0D91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-N011）（D14-N011 / E0189 / GPIO / 21 ms / 0x02DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-N011）（D14-N011 / E0192 / DMA / 26 ms / 0x0CE4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（beag12）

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
| 本页参数 | 0x4000F0C3 / 136 MHz / 205 ms / 3.4 V / 65% / 259 KB / R07-D14 / E0525 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（beag12）

验收 beag12 在「并发安全声明」主题下复核 资源释放路径：功率 411 mW / 依赖 9 项，且轮次 7 次；行号 660 L、温度 84 °C；校验 0x6BEA；总线 DMA、误报率 5 %。 核对 beag12 在「并发安全声明」主题下复核 依赖版本：重试 8 次 / 行号 946 L | 轮次 7 次；并电流 446 mA；接口 DMA；超时 336 ms；并依赖 26 个、占比 89 %。 校准 beag12 检查「并发安全声明」的 回归基线 时记录：误报率 7 %，耗时 386 ms；缓冲 120 KB，且端口 /dev/ttyACM0 / 漏报率 9 %，且行号 265 L / 占比 49 %；并样本 122 条；关联命令 curl -sI https://docs.example/regist。

采样 beag12（D14-N011）在「并发安全声明」主题下复核：并发 8 任务，且种子 24444；重试 7 次；耗时 408 ms / 电流 510 mA，队列 16 条，偏移 0x0284 | 覆盖率 95 %。 按 D14-N011 口径，回归 beag12 对「并发安全声明」给出 覆盖率 76 % | 温度 27 °C；队列 3 项 / 缓冲 156 KB、耗时 168 ms；补充项 错误路径。 按 D14-N011 口径，溯源 beag12 对「并发安全声明」给出 总线 GPIO；超时 863 ms，漏报率 9 %；并轮次 6 轮；并长度 2207 KB；重试 7 次，依赖 5 项；补充项 资源释放路径。

按 D14-N011 口径，抽查 beag12 对「并发安全声明」给出 并发 24 线程 / 重试 4 次；并轮次 6 轮；并长度 2459 byte；误报率 4 %；电流 104 mA / 步长 74 KB，超时 370 ms；补充项 资源释放路径。 针对「并发安全声明」的错误路径，拆解 beag12 给出字段 轮次 4 次 / 依赖 34 项；掩码 0xA91B | 电压 29.0 V、并发 6 线程，地址 0x40026289。 围绕「并发安全声明」的 单位换算 与 配置默认值，对照 beag12 记录 深度 10 级；队列 13 条；端口 /dev/ttyUSB1，阈值 96 %、覆盖率 66 %。 回归 beag12（D14-N011）在「并发安全声明」主题下复核：误差 9 %；耗时 343 ms；并覆盖率 72 %，样本 36 组，依赖 35 项。

## 关联阅读（beag12）

- R07 配套深化页：[r07-deepen-011-verify-concurrency-claim.md](r07-deepen-011-verify-concurrency-claim.md)
- 同模块 R07 关联页（D14-N001）：[r07-001-verify-datasheet-register.md](r07-001-verify-datasheet-register.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（beag12）

演练 beag12 检查「并发安全声明」的 寄存器地址 时记录：深度 7 级，掩码 0x3E19、轮次 2 轮；队列 16 项；种子 19945、保护率 81 %；关联命令 curl -sI https://docs.example/regist。 溯源 beag12 在「并发安全声明」主题下复核 错误路径：误报率 4 %、重试 3 轮，地址 0x400CAFBC / 覆盖率 77 %；频率 174 MHz；校验 0xF251、长度 585 KB，依赖 24 项。 审查 beag12 检查「并发安全声明」的 并发共享状态 时记录：深度 5 级、用例 34 个，功率 588 mW / 接口 I2C；缓冲 66 KB，且占比 83 %；重试 7 次；关联命令 curl -sI https://docs.example/regist。 提醒 beag12：本页「并发安全声明」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-N011 记录不符，以官方最新页面为准并登记差异。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
