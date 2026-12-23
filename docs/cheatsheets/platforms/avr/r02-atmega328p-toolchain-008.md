---
title: "ATmega328P 工具链命令速查表：构建与编译命令（ATmega328P-PU（DIP-28））"
description: "ATmega328P 工具链命令速查表：构建与编译命令；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：构建与编译命令（ATmega328P-PU（DIP-28））

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **构建与编译命令｜工具链与版本基线**：ATmega328P 使用 avr-gcc 14.2 + avr-libc 2.2.0；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。本篇聚焦「构建与编译命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **构建与编译命令 / 安装与版本复核**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；arduino-cli compile --fqbn arduino:avr:uno。先查明编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 构建与编译命令**：avr-objdump -d firmware.elf | grep -A15 __vector_1；运用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令（构建与编译命令）**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **构建与编译命令｜烧录与下载命令**：avr-size --format=avr --mcu=atmega328p firmware.elf；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **构建与编译命令 / 调试器与 GDB/寄存器查看**：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；须查看 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 或 avr-objdump -d firmware.elf | grep -A15 __vector_1 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 构建与编译命令**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；结合调试命令复验 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（构建与编译命令）**：avr-objdump -d firmware.elf | grep -A15 __vector_1；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **构建与编译命令｜固件校验、熔丝/选项与回读**：先复核 avr-size --format=avr --mcu=atmega328p firmware.elf 的校验/回读选项；PCINT 不触发（PCICR/PCMSKx 未设置） 高发于烧录链路或目标设置故障；须改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **构建与编译命令 / 低功耗与功耗测量命令**：借助 SMCR（SM2:0 + SE）进入 sleep_cpu；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 avr-objdump -d firmware.elf | grep -A15 __vector_1 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 构建与编译命令**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（构建与编译命令）**：核验日期 2026-12-16；基于 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（构建与编译命令） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 焦点: avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 构建/编译（构建与编译命令） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 烧录/下载（构建与编译命令） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 调试/寄存器查看（构建与编译命令） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0（按本表版本） | 焦点: avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 日志/产物核验（构建与编译命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |

## 命令 / 代码片段

```bash
# ATmega328P · 工具链命令 · 构建与编译命令（）
# 适用: ATmega328P-PU（DIP-28） | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO | 核验: 2026-12-16
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
```

## 使用与核验建议

本页面向 ATmega328P（ATmega328P-PU（DIP-28））的「构建与编译命令」场景，先锁定焦点资源 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与 avr-objdump -d firmware.elf / grep -A15 __vector_1，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PCINT 不触发（PCICR/PCMSKx 未设置）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- 边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「构建与编译命令」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「构建与编译命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATmega328P-PU（DIP-28））：围绕「构建与编译命令」在 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 上搭建最小测试，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并查验 `PCMSK0/PCMSK1/PCMSK2` 的读回值。
- 任务 B：以 avr-objdump -d firmware.elf / grep -A15 __vector_1 作交叉排查，对照 `OCR0A/OCR0B` 与 `WDT_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「外部晶振 fuse 写错导致 ISP 时钟失效/无法再下载」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 构建与编译命令 | 焦点: avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：核验口径：ATmega328P 的 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与 avr-objdump -d firmware.elf | grep -A15 __vector_1 相关数据来自 Microchip ATmega328P Datasheet DS40002061 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-atmega328p-toolchain-009.md)

---

**上一篇**：[ATmega328P 工具链命令速查表：目标芯片/板级选择（Arduino Nano V3](./r02-atmega328p-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：烧录与下载命令（ATmega328P-AU（TQFP-3](./r02-atmega328p-toolchain-009.md)
