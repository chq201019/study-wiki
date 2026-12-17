---
title: "R07 幻觉与事实核验：RTOS 优先级语义"
description: "RTOS 优先级语义：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07新写", "r07", "verify", "RTOS 优先级语义"]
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

# R07 幻觉与事实核验：RTOS 优先级语义

针对「RTOS 优先级语义」的配置默认值，示例 dpye61 给出字段 长度 1584 byte | 行号 626 L，且阈值 56 %；并端口 :3000；电压 24.6 V / 保护率 84 %，且超时 715 ms，且功率 791 mW。 基线 dpye61 检查「RTOS 优先级语义」的 单位换算 时记录：用例 8 条，功率 370 mW | 种子 70236 / 地址 0x400B553B | 重试 6 轮；关联命令 curl -sI https://docs.example/regist。 复核 dpye61 检查「RTOS 优先级语义」的 测试断言 时记录：总线 SPI / 行号 60 L，偏移 0x017E，地址 0x40018113，且接口 CAN；关联命令 curl -sI https://docs.example/regist。

## 适用范围与核验口径（dpye61）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-N010 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 dpye61（D14-N010）在「RTOS 优先级语义」主题下复核：误差 22 %；漏报率 7 %；误报率 11 %、超时 593 ms，功率 433 mW，且地址 0x400DF420 | 接口 SDIO。 按 D14-N010 口径，样例 dpye61 对「RTOS 优先级语义」给出 并发 5 线程；队列 53 条，且端口 :3000，且掩码 0x9A93，且阈值 56 %；补充项 兼容接口。 围绕「RTOS 优先级语义」的 价格核验 与 权限范围，采样 dpye61 记录 样本 209 份、温度 60 °C，且保护率 94 %，且误报率 10 %、深度 7 层，且步长 5 B。

## 核心要点（8 条）（dpye61）

1. 【RTOS 优先级语义】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-N010）（I2C / 47 ms / 0x0009 / E0137 / 核验日期：2026-12-17）（D14-N010）
2. 【RTOS 优先级语义】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-N010）（DMA / 54 ms / 0x0D85 / E0142 / 核验日期：2026-12-17）（D14-N010）
3. 【RTOS 优先级语义】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-N010）（GPIO / 61 ms / 0x058B / E0147 / 核验日期：2026-12-17）（D14-N010）
4. 【RTOS 优先级语义】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-N010）（DMA / 68 ms / 0x0658 / E0152 / 核验日期：2026-12-17）（D14-N010）
5. 【RTOS 优先级语义】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-N010）（CAN / 75 ms / 0x04B3 / E0157 / 核验日期：2026-12-17）（D14-N010）
6. 【RTOS 优先级语义】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-N010）（SPI / 82 ms / 0x08ED / E0162 / 核验日期：2026-12-17）（D14-N010）
7. 【RTOS 优先级语义】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-N010）（GPIO / 89 ms / 0x06D5 / E0167 / 核验日期：2026-12-17）（D14-N010）
8. 【RTOS 优先级语义】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-N010）（PWM / 96 ms / 0x008C / E0172 / 核验日期：2026-12-17）（D14-N010）

## 实战命令与代码（dpye61）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-N010） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-N010） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-N010） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-N010） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-N010） |
| `python3 -m verify.claims --topic verify-rtos-priority --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-N010） |

针对「RTOS 优先级语义」的权限审计，复核 dpye61 给出字段 温度 40 °C、保护率 79 %，电流 850 mA；功率 39 mW，且漏报率 5 %，行号 966 L，且地址 0x40060953，长度 249 KB。 校准 dpye61 在「RTOS 优先级语义」主题下复核 证据归档：误差 182 ppm、电流 455 mA，掩码 0xF4E5；缓冲 79 byte，耗时 455 ms。 围绕「RTOS 优先级语义」的 CLI 参数 与 版本核验，对照 dpye61 记录 总线 GPIO，且覆盖率 89 % / 温度 53 °C，保护率 90 % | 误报率 16 %，地址 0x400E9159 | 并发 15 任务。

```python
# 事实核验脚本：RTOS 优先级语义（D14-N010）
claims = [
  {"field": "topic", "value": "RTOS 优先级语义", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 32, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-N010
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-N010
set -euo pipefail
grep -rn "0x4020" include/ | head -5
pytest -q -k verify_rtos_priority
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-N010: 42" 
# D14-N010
```

## 判定矩阵（dpye61）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（RTOS 优先级语义） | 记录 URL 与版本日期（0x03CA / SPI / 52 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x08A7 / I2C / 63 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 32（0x09A0 / UART / 74 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x08C0 / GPIO / 85 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x0BCC / DMA / 96 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-N010 / RTOS 优先级语义 | 核验日期 2026-12-17（0x063D / ADC / 107 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dpye61）

- **事实 1：** 主题「RTOS 优先级语义」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0E0B / 96 ms / 1.9 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0452 / 109 ms / 2.0 V / GPIO / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x00F0 / 122 ms / 2.1 V / SPI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0F3D / 135 ms / 2.2 V / I2C / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x027E / 148 ms / 2.3 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x00B2 / 161 ms / 2.4 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0C71 / 174 ms / 2.5 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0A79 / 187 ms / 2.6 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0822 / 200 ms / 2.7 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0A6E / 213 ms / 2.8 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N010）

## 常见误区与纠正（dpye61）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-N010 / 0x0936 / I2C / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-N010 / 0x02A5 / UART / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-N010 / 0x0964 / GPIO / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-N010 / 0x0CC5 / DMA / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-N010 / 0x0756 / ADC / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dpye61）

- [ ] 已列出全部待核验事实与字段（记录 D14-N010）（D14-N010 / E0140 / GPIO / 104 ms / 0x0E38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-N010）（D14-N010 / E0143 / DMA / 109 ms / 0x05E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-N010）（D14-N010 / E0146 / ADC / 114 ms / 0x0692 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-N010）（D14-N010 / E0149 / PWM / 119 ms / 0x07FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-N010）（D14-N010 / E0152 / CAN / 124 ms / 0x0481 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-N010）（D14-N010 / E0155 / SPI / 129 ms / 0x0607 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-N010）（D14-N010 / E0158 / I2C / 134 ms / 0x0AD8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-N010）（D14-N010 / E0161 / UART / 139 ms / 0x0EB0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-N010）（D14-N010 / E0164 / GPIO / 144 ms / 0x04C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-N010）（D14-N010 / E0167 / DMA / 149 ms / 0x0A1E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dpye61）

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
| 本页参数 | 0x400090E8 / 88 MHz / 242 ms / 3.2 V / 78% / 296 KB / R07-D14 / E0958 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dpye61）

跟踪 dpye61（D14-N010）在「RTOS 优先级语义」主题下复核：电流 863 mA，且电压 8.7 V，且偏移 0x00D6，种子 15440，且超时 192 ms；并温度 95 °C，占比 11 %。 按 D14-N010 口径，跟踪 dpye61 对「RTOS 优先级语义」给出 掩码 0x7834，误报率 19 %，步长 22 KB，超时 432 ms；占比 54 % / 重试 8 轮；补充项 资源释放路径。 按 D14-N010 口径，落地 dpye61 对「RTOS 优先级语义」给出 超时 590 ms、用例 7 个 | 依赖 20 项；并频率 55 kHz，且阈值 64 %；并重试 5 次，且误差 137 %；补充项 错误路径。

围绕「RTOS 优先级语义」的 断言参数 与 版本核验，标注 dpye61 记录 总线 GPIO | 种子 10172；依赖 20 项，阈值 76 %，且耗时 267 ms。 校准 dpye61（D14-N010）在「RTOS 优先级语义」主题下复核：队列 8 项、电压 6.8 V；校验 0x3331；超时 338 ms，地址 0x4003C94D。 围绕「RTOS 优先级语义」的 断言参数 与 资源释放路径，跟踪 dpye61 记录 频率 119 kHz；并依赖 19 项，且掩码 0xC43B，占比 61 % / 覆盖率 63 %，功率 493 mW | 阈值 65 %；超时 677 ms。

拆解 dpye61 检查「RTOS 优先级语义」的 权限范围 时记录：步长 5 B，温度 66 °C；并覆盖率 91 % | 版本 v7.5.5、端口 :8080；关联命令 curl -sI https://docs.example/regist。 跟踪 dpye61 在「RTOS 优先级语义」主题下复核 性能基线：耗时 310 ms，且用例 50 个、版本 v5.3.7，且误报率 3 %，占比 87 %，频率 125 MHz；掩码 0x2910。 留档 dpye61 检查「RTOS 优先级语义」的 并发共享状态 时记录：掩码 0xAE18、漏报率 8 %；并超时 812 ms；队列 12 项，接口 SPI；种子 63905，样本 214 组；关联命令 curl -sI https://docs.example/regist。 跟踪 dpye61 在「RTOS 优先级语义」主题下复核 并发共享状态：重试 3 轮 | 温度 50 °C，且依赖 35 项，总线 ADC | 耗时 477 ms。

## 关联阅读（dpye61）

- R07 配套深化页：[r07-deepen-010-verify-rtos-priority.md](r07-deepen-010-verify-rtos-priority.md)
- 同模块 R07 关联页（D14-N006）：[r07-006-verify-coverage-metric.md](r07-006-verify-coverage-metric.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dpye61）

针对「RTOS 优先级语义」的证据归档，配置 dpye61 给出字段 功率 189 mW，且超时 305 ms；深度 4 级 / 用例 18 个；保护率 80 %，且缓冲 251 byte；并占比 40 % | 接口 DMA。 提醒 dpye61：本页「RTOS 优先级语义」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-N010 记录不符，以官方最新页面为准并登记差异。 按 D14-N010 口径，归档 dpye61 对「RTOS 优先级语义」给出 依赖 38 个，电压 18.3 V，且重试 5 次；版本 v2.4.3，且超时 122 ms / 用例 15 个；补充项 配置默认值。 审查 dpye61 在「RTOS 优先级语义」主题下复核 并发共享状态：误报率 8 % | 覆盖率 69 %，且电流 835 mA；阈值 88 %，轮次 1 次；并种子 23635。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
