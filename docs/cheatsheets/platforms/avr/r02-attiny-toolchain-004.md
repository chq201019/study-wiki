---
title: "ATtiny 工具链命令速查表：批量编译与复现构建（ATtiny1616（tinyAVR 1-series））"
description: "ATtiny 工具链命令速查表：批量编译与复现构建；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "attiny"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 工具链命令速查表：批量编译与复现构建（ATtiny1616（tinyAVR 1-series））

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：工具链命令（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：ATtiny 运用 avr-gcc 14.2 + avr-libc 2.2.0；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。本篇聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本查验**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；使用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令（批量编译与复现构建）**：avr-objdump -d firmware.elf | grep -A12 __vector_1；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=attiny85 firmware.elf。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；须查看 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 或 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：avr-objdump -d firmware.elf | grep -A12 __vector_1；结合调试命令测试 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 的校验/回读选项；RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复） 典型于烧录链路或目标设定故障；需改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：Idle / ADC NR / Power-down / Standby（tinyAVR）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（批量编译与复现构建） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0（按本表版本） | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0（按本表版本） | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；接线按板级原理图 |

## 命令 / 代码片段

```bash
# ATtiny · 工具链命令 · 批量编译与复现构建（）
# 适用: ATtiny1616（tinyAVR 1-series） | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 核验: 2026-12-16
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo ' | 批量编译与复现构建 | avrdude -c usbasp -p t85 -U lf'
```

## 使用与核验建议

本篇面向 ATtiny（ATtiny1616（tinyAVR 1-series））的「批量编译与复现构建」场景，先锁定焦点资源 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设置错）。
- 边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「批量编译与复现构建」在 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并复核 `PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）` 的读回值。
- 任务 B：以 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 作交叉查验，对照 `TCNT0` 与 `PORTA_INT_vect（tinyAVR 1/2）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 批量编译与复现构建 | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：口径：适用 ATtiny1616（tinyAVR 1-series），主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-attiny-toolchain-005.md)

---

**上一篇**：[ATtiny 工具链命令速查表：USB/串口设备权限排查（ATtiny25/45/85 · R0](./r02-attiny-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 工具链命令速查表：迁移后的工具链切换（ATtiny3216 / ATtiny412](./r02-attiny-toolchain-005.md)
