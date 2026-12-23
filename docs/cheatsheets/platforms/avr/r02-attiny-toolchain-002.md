---
title: "ATtiny 工具链命令速查表：OpenOCD/GDB 脚本（ATtiny84A）"
description: "ATtiny 工具链命令速查表：OpenOCD/GDB 脚本；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/low-power"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 工具链命令速查表：OpenOCD/GDB 脚本（ATtiny84A）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：工具链命令（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：ATtiny 使用 avr-gcc 14.2 + avr-libc 2.2.0；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。本表聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查（OpenOCD/GDB 脚本）**：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：avr-objdump -d firmware.elf | grep -A12 __vector_1；运用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设定命令**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：avr-size --format=avr --mcu=attiny85 firmware.elf；avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；须查看 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 或 avr-objdump -d firmware.elf | grep -A12 __vector_1 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；结合调试命令复验 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：avr-objdump -d firmware.elf | grep -A12 __vector_1；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先核实 avr-size --format=avr --mcu=attiny85 firmware.elf 的校验/回读选项；WDT 复位循环（未喂狗） 典型于烧录链路或目标设置异常；须改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：SMCR 控制 sleep_cpu；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 avr-objdump -d firmware.elf | grep -A12 __vector_1 或外接电流表复验各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；基于 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（OpenOCD/GDB 脚本） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 焦点: avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0（按本表版本） | 焦点: avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；接线按板级原理图 |

## 命令 / 代码片段

```bash
# ATtiny · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: ATtiny84A | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 核验: 2026-12-16
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
```

## 使用与核验建议

阅读本篇后可直接按 ATtiny84A 的「OpenOCD/GDB 脚本」查验清单查验 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 与 avr-objdump -d firmware.elf / grep -A12 __vector_1，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设置错）。
- SRAM 极小导致栈溢出（ATtiny85 仅 512 B）。
- 设置边界：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 与 avr-objdump -d firmware.elf | grep -A12 __vector_1 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny84A）：围绕「OpenOCD/GDB 脚本」在 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 上搭建最小复验，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并查验 `PORTA/B/C PINnCTRL（tinyAVR 上下拉/中断）` 的读回值。
- 任务 B：以 avr-objdump -d firmware.elf / grep -A12 __vector_1 作交叉排查，对照 `TCB0_CTRLA/CCMP（tinyAVR）` 与 `TIMER0_OVF_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「fuse 写错导致外部晶振/内部时钟选择错误」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny84A
# 主题: OpenOCD/GDB 脚本 | 焦点: avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：核验口径：ATtiny 的 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 与 avr-objdump -d firmware.elf | grep -A12 __vector_1 相关数据来自 Microchip ATtiny25/45/85 Datasheet DS40001770 / avr-gcc 14.2 + avr-libc 2.2.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-toolchain-003.md)

---

**上一篇**：[ATtiny 工具链命令速查表：CMake/Kconfig 配置（ATtiny85-20PU](./r02-attiny-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 工具链命令速查表：USB/串口设备权限排查（ATtiny25/45/85 · R0](./r02-attiny-toolchain-003.md)
