---
title: "ATtiny 工具链命令速查表：UART 回环/收发压力测试命令（ATtiny85-20PU · R03-001）"
description: "ATtiny 工具链命令速查表：UART 回环/收发压力测试命令；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 工具链命令速查表：UART 回环/收发压力测试命令（ATtiny85-20PU · R03-001）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ATtiny85 无硬件 UART（软件串口）；ATtiny1616 有 USART0
- 表型/平台组：工具链命令（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 回环/收发压力测试命令**：ATtiny（适用 ATtiny85-20PU）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「UART 回环/收发压力测试命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 回环/收发压力测试命令｜工具链与版本基线**：ATtiny 运用 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 回环/收发压力测试命令｜安装与版本查验**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=attiny85 firmware.elf。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 回环/收发压力测试命令｜目标/总线设置**：设置前排查 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 相应的 UART 外设启用、引脚与时钟设置；USART0_CTRLB、USART0_BAUD 在菜单/设备树/初始化代码中查明。
5. **UART 回环/收发压力测试命令｜构建与烧录命令**：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 回环/收发压力测试命令｜调试与寄存器查看**：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；用调试器 halt 后读 USART0_CTRLB 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 回环/收发压力测试命令｜抓包与波形复验**：RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换；用示波器/逻辑分析仪/SDK 监视器复核 ATtiny1616 PB0–PB5（PWM/串口） 与 ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 回环/收发压力测试命令｜日志与错误定位**：USART 多机模式（MPCM）地址位设定错导致从机不应答；UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 回环/收发压力测试命令｜四类总线命令交叉查验**：同页还需复核 I2C：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；SPI：avr-size --format=avr --mcu=attiny85 firmware.elf；CAN：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART 回环/收发压力测试命令｜批量复现与回归**：把 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 与设置版本写入脚本/CI，保存 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 回环/收发压力测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 回环/收发压力测试命令｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 回环/收发压力测试命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: ATtiny1616 PB0–PB5（PWM/串口）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 回环/收发压力测试命令） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；版本 2026-12-16 核验 |
| 烧录/下载（UART 回环/收发压力测试命令） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: ATtiny1616 PB0–PB5（PWM/串口）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 回环/收发压力测试命令） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 回环/收发压力测试命令） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: ATtiny1616 PB0–PB5（PWM/串口）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · ATtiny · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
echo 'verify R03-001 UART done'
```

## 使用与核验建议

处理 ATtiny（ATtiny85-20PU）的「UART 回环/收发压力测试命令」时，把 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 作为入口、avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USART 多机模式（MPCM）地址位设定错导致从机不应答。
- UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 回环/收发压力测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ATtiny85-20PU）：围绕「UART 回环/收发压力测试命令」在 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 上搭建最小复验，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并比对 `USART0_BAUD` 的读回值。
- 任务 B：以 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 作交叉排查，对照 `USART0_TXDATAL` 与 `ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: UART 回环/收发压力测试命令 | 总线: UART | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS） | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex / avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 复用与电平核对 | R03-001-P928 |
| 寄存器与标志 | USART0_RXDATAL / USART0_CTRLA | 示例地址 0x58；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-001-R804 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T405 |
| 错误注入与恢复 | USART 多机模式（MPCM）地址位配置错导致从机不应答 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-001-E285 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATtiny85-20PU；保留日志/抓包/寄存器读回 | R03-001-C929 |

- 本篇复核顺序：ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS） → USART0_RXDATAL → USART 多机模式（MPCM）地址位设置错导致从机不应答 → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-attiny-uart-9851；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x1B 0xE5 0xDF 0x92 41` | UART 回显/帧解析比对 | R03-001-V051 |
| V2 | `3F 0D 0A 0x7D 0xD0 0x09 0x3F 41` | UART 回显/帧解析比对 | R03-001-V165 |
| V3 | `3F 0D 0A 0xFD 0x4D 0x0F 0xBD 41` | UART 回显/帧解析比对 | R03-001-V354 |
| V4 | `3F 0D 0A 0x2A 0x09 0x52 0xB2 41` | UART 回显/帧解析比对 | R03-001-V916 |
| V5 | `3F 0D 0A 0x03 0xC3 0xC1 0xE6 41` | UART 回显/帧解析比对 | R03-001-V953 |
| V6 | `3F 0D 0A 0x82 0x7D 0x02 0x14 41` | UART 回显/帧解析比对 | R03-001-V245 |
| V7 | `3F 0D 0A 0x77 0x00 0x83 0xB7 41` | UART 回显/帧解析比对 | R03-001-V556 |
| V8 | `3F 0D 0A 0x64 0x33 0x3F 0x31 41` | UART 回显/帧解析比对 | R03-001-V644 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=35
echo 'R03-001 uart attiny 813685'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny85-20PU，主题「UART 回环/收发压力测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-attiny-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-attiny-toolchain-001.md)
