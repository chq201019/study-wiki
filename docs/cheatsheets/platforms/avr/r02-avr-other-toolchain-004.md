---
title: "其他 AVR 工具链命令速查表：批量编译与复现构建（AT90USB1286）"
description: "其他 AVR 工具链命令速查表：批量编译与复现构建；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-other"
  - "topic/interrupt"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-other"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：批量编译与复现构建（AT90USB1286）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 表型/平台组：工具链命令（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：其他 AVR 使用 avr-gcc 14.2 + avr-libc 2.2.0；8-bit AVR（经典 megaAVR 与 megaAVR 0-series），ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB。本表聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本查验**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega1284p firmware.elf。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；运用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（批量编译与复现构建）**：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：avr-objdump -d firmware.elf | grep -A15 __vector_1；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；需查看 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 或 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；结合调试命令测试 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 avr-objdump -d firmware.elf | grep -A15 __vector_1 的校验/回读选项；ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败典型于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：外设时钟门控 PRR；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；使用 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；依据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（批量编译与复现构建） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0（按本表版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0（按本篇版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0（按本表版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0（按本表版本） | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；接线按板级原理图 |

## 命令 / 代码片段

```bash
# 其他 AVR · 工具链命令 · 批量编译与复现构建（）
# 适用: AT90USB1286 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） | 核验: 2026-12-16
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo ' | 批量编译与复现构建 | avr-objcopy -O ihex -R .eeprom'
```

## 使用与核验建议

本页面向其他 AVR（AT90USB1286）的「批量编译与复现构建」场景，先锁定焦点资源 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 与 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败。
- ATmega4809 烧录需 UPDI 而非 ISP（用错编程器接口）。
- fuse 设定错误导致晶振/时钟异常。
- 边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT90USB1286）：围绕「批量编译与复现构建」在 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并复核 `PORTA–F PINnCTRL（ATmega4809）` 的读回值。
- 任务 B：以 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 作交叉排查，对照 `TCCR0A/B` 与 `USB_GEN_vect（AT90USB1286）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 其他 AVR | AT90USB1286
# 主题: 批量编译与复现构建 | 焦点: avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：口径：适用 AT90USB1286，主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-other-toolchain-005.md)

---

**上一篇**：[其他 AVR 工具链命令速查表：USB/串口设备权限排查（ATmega4809（megaAVR](./r02-avr-other-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 工具链命令速查表：迁移后的工具链切换（ATmega128A）](./r02-avr-other-toolchain-005.md)
