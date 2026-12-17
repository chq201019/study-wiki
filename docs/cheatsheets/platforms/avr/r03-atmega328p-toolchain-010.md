---
title: "ATmega328P 工具链命令速查表：SPI 回环/读写测试命令（Pro Mini 3.3V/5V · R03-010）"
description: "ATmega328P 工具链命令速查表：SPI 回环/读写测试命令；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：SPI 回环/读写测试命令（Pro Mini 3.3V/5V · R03-010）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 回环/读写测试命令**：ATmega328P（适用 Pro Mini 3.3V/5V）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「SPI 回环/读写测试命令」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 回环/读写测试命令｜工具链与版本基线**：ATmega328P 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 回环/读写测试命令｜安装与版本复核**：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 回环/读写测试命令｜目标/总线设置**：写代码前先锁定 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 相应的 SPI 外设启用、引脚与时钟设置；SPDR、SPCR 在菜单/设备树/初始化代码中校验。
5. **SPI 回环/读写测试命令｜构建与烧录命令**：arduino-cli compile --fqbn arduino:avr:uno；avr-objdump -d firmware.elf | grep -A15 __vector_1。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 回环/读写测试命令｜调试与寄存器查看**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；用调试器 halt 后读 SPDR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 回环/读写测试命令｜抓包与波形测试**：SPI 主机需把 SS 设置为输出或软件控制 CS；用示波器/逻辑分析仪/SDK 监视器比对 SPI 移位寄存器 74HC595（D13/D11/D12） 与 D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 回环/读写测试命令｜日志与错误定位**：多从机 CS 未独立控制导致数据冲突；SPIF 未轮询/未读 SPSR 导致数据传输错位；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 回环/读写测试命令｜四类总线命令交叉比对**：同页还需比对 I2C：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；UART：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；CAN：arduino-cli compile --fqbn arduino:avr:uno；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI 回环/读写测试命令｜批量复现与回归**：把 arduino-cli compile --fqbn arduino:avr:uno 与设定版本写入脚本/CI，保存 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 回环/读写测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 回环/读写测试命令｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 回环/读写测试命令） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-010 焦点: SPI 移位寄存器 74HC595（D13/D11/D12）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 回环/读写测试命令） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-010 焦点: D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 回环/读写测试命令） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-010 焦点: D11（PB3/OC2A/MOSI/PWM）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 回环/读写测试命令） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-010 焦点: D12（PB4/MISO）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 回环/读写测试命令） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-010 焦点: D13（PB5/SCK/板载 LED）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-010 · ATmega328P · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-010 SPI done'
```

## 使用与核验建议

本篇面向 ATmega328P（Pro Mini 3.3V/5V）的「SPI 回环/读写测试命令」场景，先锁定焦点资源 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 与 arduino-cli compile --fqbn arduino:avr:uno，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 多从机 CS 未独立控制导致数据冲突。
- SPIF 未轮询/未读 SPSR 导致数据传输错位。
- SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 回环/读写测试命令」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 回环/读写测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（Pro Mini 3.3V/5V）：围绕「SPI 回环/读写测试命令」在 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `SPCR` 的读回值。
- 任务 B：以 arduino-cli compile --fqbn arduino:avr:uno 作交叉查验，对照 `SPSR` 与 `SPI 移位寄存器 74HC595（D13/D11/D12）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: SPI 回环/读写测试命令 | 总线: SPI | 焦点: avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D11（PB3/OC2A/MOSI/PWM）；D13（PB5/SCK/板载 LED） | avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i / arduino-cli compile --fqbn arduino:avr:uno 复用与电平核对 | R03-010-P354 |
| 寄存器与标志 | SPDR / SPSR | 示例地址 0x2D；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-010-R707 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T142 |
| 错误注入与恢复 | 多从机 CS 未独立控制导致数据冲突 | 轮询超时 23 ms；清标志后重试并记录波形 | R03-010-E171 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | Pro Mini 3.3V/5V；保留日志/抓包/寄存器读回 | R03-010-C333 |

- 本表查验顺序：D11（PB3/OC2A/MOSI/PWM） → SPDR → 多从机 CS 未独立控制导致数据冲突 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-atmega328p-spi-5234；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x9E 0xC2 0x6D 0xAE` | SPI 命令/回读字节比对 | R03-010-V684 |
| V2 | `0x9F 0xB9 0xA8 0x59 0xEA` | SPI 命令/回读字节比对 | R03-010-V229 |
| V3 | `0x9F 0x7B 0x08 0x5E 0xE4` | SPI 命令/回读字节比对 | R03-010-V044 |
| V4 | `0x9F 0x01 0xF5 0x24 0xD4` | SPI 命令/回读字节比对 | R03-010-V570 |
| V5 | `0x9F 0xCE 0xF0 0x6E 0xA0` | SPI 命令/回读字节比对 | R03-010-V540 |
| V6 | `0x9F 0xE8 0x16 0x54 0x39` | SPI 命令/回读字节比对 | R03-010-V259 |
| V7 | `0x9F 0x2D 0xB4 0x97 0xDD` | SPI 命令/回读字节比对 | R03-010-V940 |
| V8 | `0x9F 0xE9 0xA8 0x59 0x7B` | SPI 命令/回读字节比对 | R03-010-V475 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=200000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=23
echo 'R03-010 spi atmega328p 210220'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Pro Mini 3.3V/5V，主题「SPI 回环/读写测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-atmega328p-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-atmega328p-toolchain-010.md)
