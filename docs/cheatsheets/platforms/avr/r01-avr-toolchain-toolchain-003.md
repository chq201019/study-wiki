---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 固件/跳线（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 固件/跳线；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 固件/跳线（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USBasp 固件/跳线**：命令 `lsusb | grep -i "16c0:05dc" || lsusb | grep -i usbasp`；适用/版本：Linux；说明：USBasp VID/PID；3.3V/5V 跳线；目标供电；udev/权限。
2. **读取 Flash 备份** — 执行 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i`（avrdude 8.0）；操作要点：改 fuse/bootloader 前备份；注意读保护 lock 位；执行前确认端口/目标/权限与环境变量。
3. **Arduino as ISP**：`avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i`；版本边界：avrdude 8.0；备注：Arduino 烧 ArduinoISP 固件；RESET 接目标 RESET；10uF 电容防自动复位；失败时先看首个 error/日志，不要反复盲目重试。
4. **Arduino CLI 板卡列表**：命令 `arduino-cli board list`；适用/版本：Arduino CLI 1.x；说明：识别端口/板型；Leonardo 原生 USB 与 UNO 串口区别；驱动。
5. **查看大小** — 执行 `avr-size --mcu=atmega328p --format=avr blink.elf`（avr-size 2.40）；操作要点：对比 Flash/SRAM/EEPROM 余量；超限裁剪库/字符串/缓冲；执行前确认端口/目标/权限与环境变量。
6. **烧录 bootloader**：`avrdude -c usbasp -p m328p -U flash:w:optiboot_atmega328.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m -U efuse:w:0xFD:m`；版本边界：avrdude 8.0 / Optiboot；备注：bootloader 文件与 fuse 必须匹配板卡（UNO/Nano 不同）；先读懂 fuse 再写；失败时先看首个 error/日志，不要反复盲目重试。
7. **读取熔丝位**：命令 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；适用/版本：avrdude 8.0；说明：先备份原值；CKDIV8/BOOTSZ/BODLEVEL 等含义查 datasheet/fuse 计算器。
8. **写熔丝位** — 执行 `avrdude -c usbasp -p m328p -U lfuse:w:0xFF:m -U hfuse:w:0xD9:m -U efuse:w:0xFD:m`（avrdude 8.0）；操作要点：示例值仅对应 ATmega328P 16MHz 外部晶振配置，务必按目标核对；写错可能锁 ISP/砖；执行前确认端口/目标/权限与环境变量。
9. **avrdude 配置文件**：`avrdude -c usbasp -p m328p -U flash:r:test.hex:i -vvvv 2>&1 | head -40`；版本边界：avrdude 8.0；备注：查看通信细节/签名；接线/供电/时钟；-B 降速；失败时先看首个 error/日志，不要反复盲目重试。
10. **usbasp 固件/驱动检查**：命令 `lsusb | grep -i 16c0 && dmesg | tail -20`；适用/版本：Linux 内核；说明：USBasp VID/PID 16c0:05dc；权限/udev；固件时钟跳线（3.3V/5V）。
11. **Arduino bootloader 烧录** — 执行 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:blink.hex:i`（avrdude 8.0 / Optiboot）；操作要点：USB-TTL 接 D0/D1 交叉 + DTR 电容；先选对端口；波特率匹配 bootloader；执行前确认端口/目标/权限与环境变量。
12. **工具链版本**：`avr-gcc --version && avrdude -v | head -2`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：Arduino 自带工具链与系统包可能版本不同；统一 PATH/CI；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| USBasp 固件/跳线 | lsusb \| grep -i "16c0:05dc" \|\| lsusb \| grep -i usbasp | Linux | USBasp VID/PID；3.3V/5V 跳线；目标供电；udev/权限 |
| 读取 Flash 备份 | avrdude -c usbasp -p m328p -U flash:r:backup.hex:i | avrdude 8.0 | 改 fuse/bootloader 前备份；注意读保护 lock 位 |
| Arduino as ISP | avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i | avrdude 8.0 | Arduino 烧 ArduinoISP 固件；RESET 接目标 RESET；10uF 电容防自动复位 |
| Arduino CLI 板卡列表 | arduino-cli board list | Arduino CLI 1.x | 识别端口/板型；Leonardo 原生 USB 与 UNO 串口区别；驱动 |
| 查看大小 | avr-size --mcu=atmega328p --format=avr blink.elf | avr-size 2.40 | 对比 Flash/SRAM/EEPROM 余量；超限裁剪库/字符串/缓冲 |
| 烧录 bootloader | avrdude -c usbasp -p m328p -U flash:w:optiboot_atmega328.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m -U efuse:w:0xFD:m | avrdude 8.0 / Optiboot | bootloader 文件与 fuse 必须匹配板卡（UNO/Nano 不同）；先读懂 fuse 再写 |

## 命令 / 代码片段

```bash
# AVR 工具链/熔丝/ISP 常用命令片段（按本表顺序执行）
# USBasp 固件/跳线 | Linux
lsusb | grep -i "16c0:05dc" || lsusb | grep -i usbasp
# 读取 Flash 备份 | avrdude 8.0
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
# Arduino as ISP | avrdude 8.0
avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i
# Arduino CLI 板卡列表 | Arduino CLI 1.x
arduino-cli board list
# 查看大小 | avr-size 2.40
avr-size --mcu=atmega328p --format=avr blink.elf
```

## 使用与核验建议

本页聚焦 AVR 工具链/熔丝/ISP 的「USBasp 固件/跳线」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：USBasp VID/PID；3.3V/5V 跳线；目标供电；udev/权限。
- 边界条件：改 fuse/bootloader 前备份；注意读保护 lock 位。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「USBasp 固件/跳线」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USBasp 固件/跳线」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-avr-toolchain-toolchain-006](./r01-avr-toolchain-toolchain-006.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：Arduino CLI 编译（Arduino U](./r01-avr-toolchain-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：工具链版本（Arduino UNO / Nano](./r01-avr-toolchain-toolchain-004.md)
