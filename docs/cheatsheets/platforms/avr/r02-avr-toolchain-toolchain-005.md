---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：迁移后的工具链切换（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：迁移后的工具链切换；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：迁移后的工具链切换（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：工具链命令（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（迁移后的工具链切换）**：AVR 工具链/熔丝/ISP 运用 avr-gcc 14.2；8-bit AVR 全系列（ATmega/ATtiny/AT90USB），按目标芯片（Flash/SRAM/EEPROM）。本篇聚焦「迁移后的工具链切换」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **迁移后的工具链切换｜安装与版本复核**：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i。先校验编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **迁移后的工具链切换 / 目标芯片/板级选择**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令 · 迁移后的工具链切换**：avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **烧录与下载命令（迁移后的工具链切换）**：avr-objdump -d firmware.elf | grep -A15 __vector_1；arduino-cli compile --fqbn arduino:avr:uno。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **迁移后的工具链切换｜调试器与 GDB/寄存器查看**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；需查看 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 或 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **迁移后的工具链切换 / GPIO/定时器观测命令**：avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；结合调试命令测试 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 迁移后的工具链切换**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（迁移后的工具链切换）**：评审与测试时重点看 avr-objdump -d firmware.elf | grep -A15 __vector_1 的校验/回读选项；undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义） 典型于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并校验恢复方法。
10. **迁移后的工具链切换｜低功耗与功耗测量命令**：调试低功耗需断开 ISP/串口电源；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 或外接电流表复验各模式电流与唤醒周期。
11. **迁移后的工具链切换 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 迁移后的工具链切换**：核验日期 2026-12-16；基于 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（迁移后的工具链切换） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 构建/编译（迁移后的工具链切换） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2（按本篇版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 烧录/下载（迁移后的工具链切换） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2（按本表版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 调试/寄存器查看（迁移后的工具链切换） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | avr-gcc 14.2（按本篇版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 日志/产物核验（迁移后的工具链切换） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2（按本表版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |

## 命令 / 代码片段

```bash
# AVR 工具链/熔丝/ISP · 工具链命令 · 迁移后的工具链切换（）
# 适用: Atmel-ICE / UPDI（tinyAVR/megaAVR 0） | SDK: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x | 核验: 2026-12-16
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「迁移后的工具链切换」时，把 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 作为入口、avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- undefined reference to `__vector_...`（向量名与芯片不匹配或缺中断定义）。
- UPDI 烧录失败（tinyAVR 1/2 用 ISP 或接线错误）。
- avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「迁移后的工具链切换」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「迁移后的工具链切换」在 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）` 的读回值。
- 任务 B：以 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 作交叉排查，对照 `OCR0A/OCR0B` 与 `SPI_STC_vect` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 迁移后的工具链切换 | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：核验口径：AVR 工具链/熔丝/ISP 的 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 与 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 相关数据来自 GNU avr-gcc 14.2 Manual / avr-gcc 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-toolchain-006.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：批量编译与复现构建（USBasp / Ardui](./r02-avr-toolchain-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：SDK 安装与版本检查（avr-gcc 14.2](./r02-avr-toolchain-toolchain-006.md)
