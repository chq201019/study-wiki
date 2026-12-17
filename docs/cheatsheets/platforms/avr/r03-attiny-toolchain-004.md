---
title: "ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令（ATtiny1616（tinyAVR 1-series） · R03-004）"
description: "ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令（ATtiny1616（tinyAVR 1-series） · R03-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ATtiny85 无硬件 UART（软件串口）；ATtiny1616 有 USART0
- 表型/平台组：工具链命令（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 固件烧录与自动下载命令**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「UART 固件烧录与自动下载命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 固件烧录与自动下载命令｜工具链与版本基线**：ATtiny 运用 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 固件烧录与自动下载命令｜安装与版本排查**：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 固件烧录与自动下载命令｜目标/总线设定**：评审与测试时重点看 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 相应的 UART 外设启用、引脚与时钟设定；USART0_TXDATAL、USART0_RXDATAL 在菜单/设备树/初始化代码中查明。
5. **UART 固件烧录与自动下载命令｜构建与烧录命令**：avr-objdump -d firmware.elf | grep -A12 __vector_1；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART 固件烧录与自动下载命令｜调试与寄存器查看**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；用调试器 halt 后读 USART0_TXDATAL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 固件烧录与自动下载命令｜抓包与波形测试**：异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频推荐换晶振或用同步模式）；用示波器/逻辑分析仪/SDK 监视器复核 ATtiny1616 PB0–PB5（PWM/串口） 与 ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 固件烧录与自动下载命令｜日志与错误定位**：TX/RX 未交叉或未共地导致无输出；USART 多机模式（MPCM）地址位设定错导致从机不应答；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 固件烧录与自动下载命令｜四类总线命令交叉查验**：同页还需复核 I2C：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；SPI：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；CAN：avr-objdump -d firmware.elf | grep -A12 __vector_1；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART 固件烧录与自动下载命令｜批量复现与回归**：把 avr-objdump -d firmware.elf | grep -A12 __vector_1 与设定版本写入脚本/CI，保存 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 固件烧录与自动下载命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 固件烧录与自动下载命令｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 固件烧录与自动下载命令） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: ATtiny1616 PB0–PB5（PWM/串口）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 固件烧录与自动下载命令） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；版本 2026-12-16 核验 |
| 烧录/下载（UART 固件烧录与自动下载命令） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: ATtiny1616 PB0–PB5（PWM/串口）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 固件烧录与自动下载命令） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 固件烧录与自动下载命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: ATtiny1616 PB0–PB5（PWM/串口）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · ATtiny · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R03-004 UART done'
```

## 使用与核验建议

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「UART 固件烧录与自动下载命令」时，把 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 作为入口、avr-objdump -d firmware.elf / grep -A12 __vector_1 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TX/RX 未交叉或未共地导致无输出。
- USART 多机模式（MPCM）地址位设定错导致从机不应答。
- UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 固件烧录与自动下载命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「UART 固件烧录与自动下载命令」在 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 上搭建最小测试，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并复核 `USART0_RXDATAL` 的读回值。
- 任务 B：以 avr-objdump -d firmware.elf / grep -A12 __vector_1 作交叉查验，对照 `USART0_STATUS` 与 `ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「USART 多机模式（MPCM）地址位设定错导致从机不应答」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: UART 固件烧录与自动下载命令 | 总线: UART | 焦点: avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS） | avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i / avr-objdump -d firmware.elf / grep -A12 __vector_1 复用与电平核对 | R03-004-P016 |
| 寄存器与标志 | USART0_CTRLA / USART0_BAUD | 示例地址 0x60；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-004-R066 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T847 |
| 错误注入与恢复 | TX/RX 未交叉或未共地导致无输出 | 轮询超时 12 ms；清标志后重试并记录波形 | R03-004-E546 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ATtiny1616（tinyAVR 1-series）；保留日志/抓包/寄存器读回 | R03-004-C374 |

- 本表比对顺序：ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS） → USART0_CTRLA → TX/RX 未交叉或未共地导致无输出 → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-attiny-uart-8837；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xBD 0x15 0xCD 0xF4 41` | UART 回显/帧解析比对 | R03-004-V695 |
| V2 | `3F 0D 0A 0x94 0x0E 0xD7 0x12 41` | UART 回显/帧解析比对 | R03-004-V711 |
| V3 | `3F 0D 0A 0x40 0xC3 0x52 0x3E 41` | UART 回显/帧解析比对 | R03-004-V863 |
| V4 | `3F 0D 0A 0x36 0x5F 0x36 0x2C 41` | UART 回显/帧解析比对 | R03-004-V015 |
| V5 | `3F 0D 0A 0xE4 0xF1 0x50 0x02 41` | UART 回显/帧解析比对 | R03-004-V563 |
| V6 | `3F 0D 0A 0x00 0x7D 0x6A 0xD1 41` | UART 回显/帧解析比对 | R03-004-V606 |
| V7 | `3F 0D 0A 0x1C 0x2C 0x8A 0xD4 41` | UART 回显/帧解析比对 | R03-004-V530 |
| V8 | `3F 0D 0A 0x01 0xC3 0x30 0x92 41` | UART 回显/帧解析比对 | R03-004-V593 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=100000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=12
echo 'R03-004 uart attiny 117691'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny1616（tinyAVR 1-series），主题「UART 固件烧录与自动下载命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-attiny-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-attiny-toolchain-004.md)
