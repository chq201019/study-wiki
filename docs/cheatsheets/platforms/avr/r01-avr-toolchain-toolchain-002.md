---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：Arduino CLI 编译（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：Arduino CLI 编译；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：Arduino CLI 编译（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Arduino CLI 编译**：命令 `arduino-cli compile --fqbn arduino:avr:uno blink`；适用/版本：Arduino CLI 1.x / AVR Core 1.8.6；说明：FQBN 按板卡（uno/mega/nano/leonardo）；库管理/额外开发板 URL。
2. **UPDI 烧录（megaAVR 0）** — 执行 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f blink.hex --erase`（pymcuprog 3.x / Microchip）；操作要点：UPDI 单线；串口适配需电阻/电平；AVRISP/AVRDUDE 不支持 UPDI；执行前确认端口/目标/权限与环境变量。
3. **设置 Lock 位**：`avrdude -c usbasp -p m328p -U lock:w:0xFF:m`；版本边界：avrdude 8.0；备注：0xFF 解锁/无效保护；产品保护位与解锁流程需规划；失败时先看首个 error/日志，不要反复盲目重试。
4. **工具链版本**：命令 `avr-gcc --version && avrdude -v | head -2`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：Arduino 自带工具链与系统包可能版本不同；统一 PATH/CI。
5. **熔丝恢复/高压编程** — 执行 `avrdude -c usbasp -p m328p -U hfuse:r:-:h`（AVR 高压编程器（HVPP/HVSP））；操作要点：RSTDISBL/DWEN/SPIEN 误烧后 ISP 失效，需高压并行/串行编程器恢复；建议先备份 fuse；执行前确认端口/目标/权限与环境变量。
6. **usbasp 固件/驱动检查**：`lsusb | grep -i 16c0 && dmesg | tail -20`；版本边界：Linux 内核；备注：USBasp VID/PID 16c0:05dc；权限/udev；固件时钟跳线（3.3V/5V）；失败时先看首个 error/日志，不要反复盲目重试。
7. **串口监控**：命令 `minicom -D /dev/ttyUSB0 -b 115200`；适用/版本：minicom 2.9；说明：UNO 默认 9600/115200 按代码；Leonardo 端口重置后需等待；退出 Ctrl+A Ctrl+Q。
8. **读取 Flash 备份** — 执行 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i`（avrdude 8.0）；操作要点：改 fuse/bootloader 前备份；注意读保护 lock 位；执行前确认端口/目标/权限与环境变量。
9. **Arduino as ISP**：`avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i`；版本边界：avrdude 8.0；备注：Arduino 烧 ArduinoISP 固件；RESET 接目标 RESET；10uF 电容防自动复位；失败时先看首个 error/日志，不要反复盲目重试。
10. **PlatformIO**：命令 `pio run -e uno -t upload && pio device monitor -b 9600`；适用/版本：PlatformIO Core 6.x；说明：platformio.ini board/framework；上传参数/端口；库版本固定。
11. **编译 C 源** — 执行 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -Wall -o blink.elf blink.c`（avr-gcc 7.3.0）；操作要点：正确 MCU 与 F_CPU；-Os 省 Flash；链接需 -lm 时加；执行前确认端口/目标/权限与环境变量。
12. **反汇编**：`avr-objdump -d -S blink.elf > blink.lst`；版本边界：avr-objdump 2.40；备注：排查优化/时序/中断向量；-S 需调试符号；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Arduino CLI 编译 | arduino-cli compile --fqbn arduino:avr:uno blink | Arduino CLI 1.x / AVR Core 1.8.6 | FQBN 按板卡（uno/mega/nano/leonardo）；库管理/额外开发板 URL |
| UPDI 烧录（megaAVR 0） | pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f blink.hex --erase | pymcuprog 3.x / Microchip | UPDI 单线；串口适配需电阻/电平；AVRISP/AVRDUDE 不支持 UPDI |
| 设置 Lock 位 | avrdude -c usbasp -p m328p -U lock:w:0xFF:m | avrdude 8.0 | 0xFF 解锁/无效保护；产品保护位与解锁流程需规划 |
| 工具链版本 | avr-gcc --version && avrdude -v \| head -2 | avr-gcc 7.3.0 / avrdude 8.0 | Arduino 自带工具链与系统包可能版本不同；统一 PATH/CI |
| 熔丝恢复/高压编程 | avrdude -c usbasp -p m328p -U hfuse:r:-:h | AVR 高压编程器（HVPP/HVSP） | RSTDISBL/DWEN/SPIEN 误烧后 ISP 失效，需高压并行/串行编程器恢复；建议先备份 fuse |
| usbasp 固件/驱动检查 | lsusb \| grep -i 16c0 && dmesg \| tail -20 | Linux 内核 | USBasp VID/PID 16c0:05dc；权限/udev；固件时钟跳线（3.3V/5V） |

## 命令 / 代码片段

```bash
# AVR 工具链/熔丝/ISP 常用命令片段（按本表顺序执行）
# Arduino CLI 编译 | Arduino CLI 1.x / AVR Core 1.8.6
arduino-cli compile --fqbn arduino:avr:uno blink
# UPDI 烧录（megaAVR 0） | pymcuprog 3.x / Microchip
pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f blink.hex --erase
# 设置 Lock 位 | avrdude 8.0
avrdude -c usbasp -p m328p -U lock:w:0xFF:m
# 工具链版本 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc --version && avrdude -v | head -2
# 熔丝恢复/高压编程 | AVR 高压编程器（HVPP/HVSP）
avrdude -c usbasp -p m328p -U hfuse:r:-:h
```

## 使用与核验建议

在 Arduino UNO / Nano / Mega / Pro Micro 上落实「Arduino CLI 编译」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：FQBN 按板卡（uno/mega/nano/leonardo）；库管理/额外开发板 URL。
- 边界条件：UPDI 单线；串口适配需电阻/电平；AVRISP/AVRDUDE 不支持 UPDI。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「Arduino CLI 编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Arduino CLI 编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-avr-toolchain-toolchain-004](./r01-avr-toolchain-toolchain-004.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：设置 Lock 位（ATmega328P / A](./r01-avr-toolchain-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 固件/跳线（ATmega328P](./r01-avr-toolchain-toolchain-003.md)
