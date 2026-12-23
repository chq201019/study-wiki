---
title: "ATmega328P 工具链命令速查表：PlatformIO 编译烧录（ATmega328P-PU (Arduino UNO R3)）"
description: "ATmega328P 工具链命令速查表：PlatformIO 编译烧录；适用 ATmega328P-PU (Arduino UNO R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU (Arduino UNO R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATmega328P 工具链命令速查表：PlatformIO 编译烧录（ATmega328P-PU (Arduino UNO R3)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-PU (Arduino UNO R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU (Arduino UNO R3)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PlatformIO 编译烧录**：命令 `pio run -e uno -t upload && pio device monitor -b 115200`；适用/版本：PlatformIO Core 6.x；说明：platformio.ini 配置 board/framework/upload_port；库依赖。
2. **ESP/无线模块调试** — 执行 `pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`（PlatformIO / minicom）；操作要点：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流；执行前确认端口/目标/权限与环境变量。
3. **AVR 熔丝恢复**：`avrdude -c usbasp -p m328p -U lfuse:r:-:h`；版本边界：USBasp / 高压编程器；备注：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份；失败时先看首个 error/日志，不要反复盲目重试。
4. **Arduino 核心版本**：命令 `arduino-cli core list && arduino-cli board details -b arduino:avr:uno`；适用/版本：Arduino CLI 1.x；说明：确认 AVR Core 1.8.6；FQBN/上传参数；库版本锁定。
5. **编译错误定位** — 执行 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`（avr-gcc 7.3.0）；操作要点：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称；执行前确认端口/目标/权限与环境变量。
6. **清理/重编**：`rm -rf build .pio && pio run -e uno`；版本边界：PlatformIO；备注：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现；失败时先看首个 error/日志，不要反复盲目重试。
7. **查看开发板/端口**：命令 `arduino-cli board list && arduino-cli board listall | grep -i avr`；适用/版本：Arduino CLI 1.x；说明：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
8. **烧录 bootloader** — 执行 `avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m`（avrdude 8.0）；操作要点：仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用；执行前确认端口/目标/权限与环境变量。
9. **Arduino CLI 编译**：`arduino-cli compile --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x / AVR Core 1.8.6；备注：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；失败时先看首个 error/日志，不要反复盲目重试。
10. **avrdude USBasp 烧录**：命令 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；适用/版本：avrdude 8.0；说明：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验。
11. **avrdude bootloader 烧录** — 执行 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`（avrdude 8.0）；操作要点：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader；执行前确认端口/目标/权限与环境变量。
12. **Arduino CLI 上传**：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x；备注：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| PlatformIO 编译烧录 | pio run -e uno -t upload && pio device monitor -b 115200 | PlatformIO Core 6.x | platformio.ini 配置 board/framework/upload_port；库依赖 |
| ESP/无线模块调试 | pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600 | PlatformIO / minicom | AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流 |
| AVR 熔丝恢复 | avrdude -c usbasp -p m328p -U lfuse:r:-:h | USBasp / 高压编程器 | 误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份 |
| Arduino 核心版本 | arduino-cli core list && arduino-cli board details -b arduino:avr:uno | Arduino CLI 1.x | 确认 AVR Core 1.8.6；FQBN/上传参数；库版本锁定 |
| 编译错误定位 | avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c | avr-gcc 7.3.0 | region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称 |
| 清理/重编 | rm -rf build .pio && pio run -e uno | PlatformIO | 缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现 |

## 命令 / 代码片段

```bash
# ATmega328P 常用命令片段（按本表顺序执行）
# PlatformIO 编译烧录 | PlatformIO Core 6.x
pio run -e uno -t upload && pio device monitor -b 115200
# ESP/无线模块调试 | PlatformIO / minicom
pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600
# AVR 熔丝恢复 | USBasp / 高压编程器
avrdude -c usbasp -p m328p -U lfuse:r:-:h
# Arduino 核心版本 | Arduino CLI 1.x
arduino-cli core list && arduino-cli board details -b arduino:avr:uno
# 编译错误定位 | avr-gcc 7.3.0
avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega328P「PlatformIO 编译烧录」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATmega328P-PU (Arduino UNO R3) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：platformio.ini 配置 board/framework/upload_port；库依赖。
- 边界条件：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「PlatformIO 编译烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PlatformIO 编译烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-atmega328p-toolchain-010](./r01-atmega328p-toolchain-010.md)

---

**上一篇**：[ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P：低功耗与唤](./r01-atmega328p-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：串口权限/设备（ATmega328P-AU (Ardui](./r01-atmega328p-toolchain-002.md)
