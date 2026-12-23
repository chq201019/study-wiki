---
title: "ATmega328P 工具链命令速查表：AVR 熔丝恢复（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 工具链命令速查表：AVR 熔丝恢复；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU (Arduino Nano) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATmega328P 工具链命令速查表：AVR 熔丝恢复（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AVR 熔丝恢复**：命令 `avrdude -c usbasp -p m328p -U lfuse:r:-:h`；适用/版本：USBasp / 高压编程器；说明：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份。
2. **串口监控** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9）；操作要点：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
3. **读取/写熔丝位**：`avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；版本边界：avrdude 8.0；备注：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；失败时先看首个 error/日志，不要反复盲目重试。
4. **ESP/无线模块调试**：命令 `pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；适用/版本：PlatformIO / minicom；说明：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流。
5. **安装 AVR 核心** — 执行 `arduino-cli core install arduino:avr && arduino-cli core list`（Arduino CLI 1.x）；操作要点：离线环境需预装核心；第三方板卡需额外 board URL；执行前确认端口/目标/权限与环境变量。
6. **烧录 bootloader**：`avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m`；版本边界：avrdude 8.0；备注：仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用；失败时先看首个 error/日志，不要反复盲目重试。
7. **Arduino 库管理**：命令 `arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；适用/版本：Arduino CLI 1.x；说明：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容。
8. **熔丝计算/备份** — 执行 `avrdude -c usbasp -p m328p -U lfuse:r:lfuse.hex:h -U hfuse:r:hfuse.hex:h -U efuse:r:efuse.hex:h`（avrdude 8.0）；操作要点：保存原值；改 fuse 前查计算器/datasheet；CKDIV8 默认分频；执行前确认端口/目标/权限与环境变量。
9. **ISP 读芯片签名**：`avrdude -c usbasp -p m328p -U signature:r:-:h`；版本边界：avrdude 8.0；备注：确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32；失败时先看首个 error/日志，不要反复盲目重试。
10. **编译错误定位**：命令 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称。
11. **Arduino 核心版本** — 执行 `arduino-cli core list && arduino-cli board details -b arduino:avr:uno`（Arduino CLI 1.x）；操作要点：确认 AVR Core 1.8.6；FQBN/上传参数；库版本锁定；执行前确认端口/目标/权限与环境变量。
12. **PlatformIO 编译烧录**：`pio run -e uno -t upload && pio device monitor -b 115200`；版本边界：PlatformIO Core 6.x；备注：platformio.ini 配置 board/framework/upload_port；库依赖；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| AVR 熔丝恢复 | avrdude -c usbasp -p m328p -U lfuse:r:-:h | USBasp / 高压编程器 | 误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份 |
| 串口监控 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 | 波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q |
| 读取/写熔丝位 | avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h | avrdude 8.0 | 先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高 |
| ESP/无线模块调试 | pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600 | PlatformIO / minicom | AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流 |
| 安装 AVR 核心 | arduino-cli core install arduino:avr && arduino-cli core list | Arduino CLI 1.x | 离线环境需预装核心；第三方板卡需额外 board URL |
| 烧录 bootloader | avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m | avrdude 8.0 | 仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用 |

## 命令 / 代码片段

```bash
# ATmega328P 常用命令片段（按本表顺序执行）
# AVR 熔丝恢复 | USBasp / 高压编程器
avrdude -c usbasp -p m328p -U lfuse:r:-:h
# 串口监控 | minicom 2.9
minicom -D /dev/ttyUSB0 -b 115200
# 读取/写熔丝位 | avrdude 8.0
avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h
# ESP/无线模块调试 | PlatformIO / minicom
pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600
# 安装 AVR 核心 | Arduino CLI 1.x
arduino-cli core install arduino:avr && arduino-cli core list
```

## 使用与核验建议

本页聚焦 ATmega328P 的「AVR 熔丝恢复」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega328P-AU (Arduino Nano) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份。
- 边界条件：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「AVR 熔丝恢复」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「AVR 熔丝恢复」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-atmega328p-toolchain-001](./r01-atmega328p-toolchain-001.md)

---

**上一篇**：[ATmega328P 工具链命令速查表：烧录 bootloader（ATmega328P-PU](./r01-atmega328p-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：反汇编/调试（Pro Mini 3.3V/5V · R0](./r01-atmega328p-toolchain-007.md)
