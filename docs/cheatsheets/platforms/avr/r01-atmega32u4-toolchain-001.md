---
title: "ATmega32U4 工具链命令速查表：清理/重编（ATmega32U4 (Arduino Leonardo)）"
description: "ATmega32U4 工具链命令速查表：清理/重编；适用 ATmega32U4 (Arduino Leonardo) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4 (Arduino Leonardo) / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATmega32U4 工具链命令速查表：清理/重编（ATmega32U4 (Arduino Leonardo)）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4 (Arduino Leonardo)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4 (Arduino Leonardo)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **清理/重编**：命令 `rm -rf build .pio && pio run -e uno`；适用/版本：PlatformIO；说明：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现。
2. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 115200`（minicom 2.9）；操作要点：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
3. **查看开发板/端口**：`arduino-cli board list && arduino-cli board listall | grep -i avr`；版本边界：Arduino CLI 1.x；备注：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动；失败时先看首个 error/日志，不要反复盲目重试。
4. **avrdude 读取 Flash**：命令 `avrdude -c usbasp -p m32u4 -U flash:r:backup.hex:i`；适用/版本：avrdude 8.0；说明：备份原固件；lock 位保护可能阻止读取。
5. **反汇编/调试** — 执行 `avr-objdump -d -S app.elf > app.lst`（avr-objdump 2.40）；操作要点：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR；执行前确认端口/目标/权限与环境变量。
6. **读取/写熔丝位**：`avrdude -c usbasp -p m32u4 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；版本边界：avrdude 8.0；备注：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；失败时先看首个 error/日志，不要反复盲目重试。
7. **avrdude USBasp 烧录**：命令 `avrdude -c usbasp -p m32u4 -U flash:w:app.hex:i`；适用/版本：avrdude 8.0；说明：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验。
8. **UPDI 下载（megaAVR 0）** — 执行 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`（pymcuprog 3.x）；操作要点：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平；执行前确认端口/目标/权限与环境变量。
9. **AVR 熔丝恢复**：`avrdude -c usbasp -p m328p -U lfuse:r:-:h`；版本边界：USBasp / 高压编程器；备注：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份；失败时先看首个 error/日志，不要反复盲目重试。
10. **avr-gcc 直接编译**：命令 `avr-gcc -mmcu=m32u4 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）。
11. **ESP/无线模块调试** — 执行 `pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`（PlatformIO / minicom）；操作要点：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流；执行前确认端口/目标/权限与环境变量。
12. **生成 HEX/size**：`avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m32u4 --format=avr app.elf`；版本边界：avr-gcc 7.3.0 / avr-size 2.40；备注：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 清理/重编 | rm -rf build .pio && pio run -e uno | PlatformIO | 缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | 波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| avrdude 读取 Flash | avrdude -c usbasp -p m32u4 -U flash:r:backup.hex:i | avrdude 8.0 | 备份原固件；lock 位保护可能阻止读取 |
| 反汇编/调试 | avr-objdump -d -S app.elf > app.lst | avr-objdump 2.40 | 查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR |
| 读取/写熔丝位 | avrdude -c usbasp -p m32u4 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h | avrdude 8.0 | 先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高 |

## 命令 / 代码片段

```bash
# ATmega32U4 常用命令片段（按本表顺序执行）
# 清理/重编 | PlatformIO
rm -rf build .pio && pio run -e uno
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# avrdude 读取 Flash | avrdude 8.0
avrdude -c usbasp -p m32u4 -U flash:r:backup.hex:i
# 反汇编/调试 | avr-objdump 2.40
avr-objdump -d -S app.elf > app.lst
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega32U4 的「清理/重编」往往牵涉时钟、复用与电平三处约束，ATmega32U4 (Arduino Leonardo) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现。
- 边界条件：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「清理/重编」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「清理/重编」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega32U4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-atmega32u4-toolchain-002](./r01-atmega32u4-toolchain-002.md)

---

**上一篇**：[ATmega32U4 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时](./r01-atmega32u4-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 工具链命令速查表：清理/重编（Arduino Micro](./r01-atmega32u4-toolchain-002.md)
