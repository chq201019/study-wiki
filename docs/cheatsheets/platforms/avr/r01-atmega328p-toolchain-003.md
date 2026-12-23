---
title: "ATmega328P 工具链命令速查表：UPDI 下载（megaAVR 0）（Pro Mini 3.3V/5V）"
description: "ATmega328P 工具链命令速查表：UPDI 下载（megaAVR 0）；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATmega328P 工具链命令速查表：UPDI 下载（megaAVR 0）（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UPDI 下载（megaAVR 0）**：命令 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`；适用/版本：pymcuprog 3.x；说明：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平。
2. **ISP 读芯片签名** — 执行 `avrdude -c usbasp -p m328p -U signature:r:-:h`（avrdude 8.0）；操作要点：确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32；执行前确认端口/目标/权限与环境变量。
3. **串口权限/设备**：`ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg | tail -20`；版本边界：Linux；备注：CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口；失败时先看首个 error/日志，不要反复盲目重试。
4. **反汇编/调试**：命令 `avr-objdump -d -S app.elf > app.lst`；适用/版本：avr-objdump 2.40；说明：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
5. **安装 AVR 核心** — 执行 `arduino-cli core install arduino:avr && arduino-cli core list`（Arduino CLI 1.x）；操作要点：离线环境需预装核心；第三方板卡需额外 board URL；执行前确认端口/目标/权限与环境变量。
6. **烧录 bootloader**：`avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m`；版本边界：avrdude 8.0；备注：仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用；失败时先看首个 error/日志，不要反复盲目重试。
7. **生成 HEX/size**：命令 `avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m328p --format=avr app.elf`；适用/版本：avr-gcc 7.3.0 / avr-size 2.40；说明：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss。
8. **读取/写熔丝位** — 执行 `avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`（avrdude 8.0）；操作要点：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；执行前确认端口/目标/权限与环境变量。
9. **编译错误定位**：`avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；版本边界：avr-gcc 7.3.0；备注：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称；失败时先看首个 error/日志，不要反复盲目重试。
10. **AVR 熔丝恢复**：命令 `avrdude -c usbasp -p m328p -U lfuse:r:-:h`；适用/版本：USBasp / 高压编程器；说明：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份。
11. **串口/ISP 权限** — 执行 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`（Linux）；操作要点：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口；执行前确认端口/目标/权限与环境变量。
12. **avrdude 读取 Flash**：`avrdude -c usbasp -p m328p -U flash:r:backup.hex:i`；版本边界：avrdude 8.0；备注：备份原固件；lock 位保护可能阻止读取；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| UPDI 下载（megaAVR 0） | pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase | pymcuprog 3.x | megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平 |
| ISP 读芯片签名 | avrdude -c usbasp -p m328p -U signature:r:-:h | avrdude 8.0 | 确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32 |
| 串口权限/设备 | ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg \| tail -20 | Linux | CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口 |
| 反汇编/调试 | avr-objdump -d -S app.elf > app.lst | avr-objdump 2.40 | 查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR |
| 安装 AVR 核心 | arduino-cli core install arduino:avr && arduino-cli core list | Arduino CLI 1.x | 离线环境需预装核心；第三方板卡需额外 board URL |
| 烧录 bootloader | avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m | avrdude 8.0 | 仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用 |

## 命令 / 代码片段

```bash
# ATmega328P 常用命令片段（按本表顺序执行）
# UPDI 下载（megaAVR 0） | pymcuprog 3.x
pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase
# ISP 读芯片签名 | avrdude 8.0
avrdude -c usbasp -p m328p -U signature:r:-:h
# 串口权限/设备 | Linux
ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg | tail -20
# 反汇编/调试 | avr-objdump 2.40
avr-objdump -d -S app.elf > app.lst
# 安装 AVR 核心 | Arduino CLI 1.x
arduino-cli core install arduino:avr && arduino-cli core list
```

## 使用与核验建议

本表用于 ATmega328P 的「UPDI 下载（megaAVR 0）」核对：先确认供电/共地与 Pro Mini 3.3V/5V 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平。
- 边界条件：确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「UPDI 下载（megaAVR 0）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UPDI 下载（megaAVR 0）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-atmega328p-toolchain-005](./r01-atmega328p-toolchain-005.md)

---

**上一篇**：[ATmega328P 工具链命令速查表：串口权限/设备（ATmega328P-AU (Ardui](./r01-atmega328p-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：读取/写熔丝位（ATmega328PB](./r01-atmega328p-toolchain-004.md)
