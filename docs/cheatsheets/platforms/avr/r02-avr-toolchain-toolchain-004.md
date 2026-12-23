---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：批量编译与复现构建（USBasp / Arduino as ISP）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：批量编译与复现构建；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：批量编译与复现构建（USBasp / Arduino as ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：工具链命令（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：AVR 工具链/熔丝/ISP 运用 avr-gcc 14.2；8-bit AVR 全系列（ATmega/ATtiny/AT90USB），按目标芯片（Flash/SRAM/EEPROM）。本篇聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本排查**：avr-objdump -d firmware.elf | grep -A15 __vector_1；arduino-cli compile --fqbn arduino:avr:uno。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；使用本篇文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令（批量编译与复现构建）**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega328p firmware.elf。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；需查看 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i 或 avr-objdump -d firmware.elf | grep -A15 __vector_1 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；结合调试命令复验 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 的校验/回读选项；avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） 典型于烧录链路或目标设置异常；须改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：工具链支持 sleep 模式代码编译（avr/sleep.h）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；参照 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（批量编译与复现构建） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x | 焦点: avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2（按本篇版本） | 焦点: avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2（按本表版本） | 焦点: avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2（按本表版本） | 焦点: avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2（按本篇版本） | 焦点: avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；接线按板级原理图 |

## 命令 / 代码片段

```bash
# AVR 工具链/熔丝/ISP · 工具链命令 · 批量编译与复现构建（）
# 适用: USBasp / Arduino as ISP | SDK: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x | 核验: 2026-12-16
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo ' | 批量编译与复现构建 | avrdude -c usbasp -p m328p -U '
```

## 使用与核验建议

本篇面向 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「批量编译与复现构建」场景，先锁定焦点资源 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i 与 avr-objdump -d firmware.elf / grep -A15 __vector_1，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）。
- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）。
- 边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（USBasp / Arduino as ISP）：围绕「批量编译与复现构建」在 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `UPDI 引脚（单线，按型号引脚表）` 的读回值。
- 任务 B：以 avr-objdump -d firmware.elf / grep -A15 __vector_1 作交叉排查，对照 `OCR1A/OCR1B` 与 `PCINT0_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 批量编译与复现构建 | 焦点: avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：口径：适用 USBasp / Arduino as ISP，主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-toolchain-005.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：USB/串口设备权限排查（PlatformIO](./r02-avr-toolchain-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：迁移后的工具链切换（Atmel-ICE / UP](./r02-avr-toolchain-toolchain-005.md)
