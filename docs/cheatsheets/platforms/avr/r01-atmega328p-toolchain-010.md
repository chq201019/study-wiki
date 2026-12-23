---
title: "ATmega328P 工具链命令速查表：Arduino 库管理（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 工具链命令速查表：Arduino 库管理；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 工具链命令速查表：Arduino 库管理（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Arduino 库管理**：命令 `arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；适用/版本：Arduino CLI 1.x；说明：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容。
2. **编译错误定位** — 执行 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`（avr-gcc 7.3.0）；操作要点：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称；执行前确认端口/目标/权限与环境变量。
3. **串口权限/设备**：`ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg | tail -20`；版本边界：Linux；备注：CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口；失败时先看首个 error/日志，不要反复盲目重试。
4. **ISP 读芯片签名**：命令 `avrdude -c usbasp -p m328p -U signature:r:-:h`；适用/版本：avrdude 8.0；说明：确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32。
5. **生成 HEX/size** — 执行 `avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m328p --format=avr app.elf`（avr-gcc 7.3.0 / avr-size 2.40）；操作要点：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；执行前确认端口/目标/权限与环境变量。
6. **avrdude USBasp 烧录**：`avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；失败时先看首个 error/日志，不要反复盲目重试。
7. **ESP/无线模块调试**：命令 `pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；适用/版本：PlatformIO / minicom；说明：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流。
8. **Arduino CLI 编译** — 执行 `arduino-cli compile --fqbn arduino:avr:uno .`（Arduino CLI 1.x / AVR Core 1.8.6）；操作要点：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；执行前确认端口/目标/权限与环境变量。
9. **串口监控**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9；备注：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
10. **安装 AVR 核心**：命令 `arduino-cli core install arduino:avr && arduino-cli core list`；适用/版本：Arduino CLI 1.x；说明：离线环境需预装核心；第三方板卡需额外 board URL。
11. **读取/写熔丝位** — 执行 `avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`（avrdude 8.0）；操作要点：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；执行前确认端口/目标/权限与环境变量。
12. **反汇编/调试**：`avr-objdump -d -S app.elf > app.lst`；版本边界：avr-objdump 2.40；备注：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Arduino 库管理 | arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list | Arduino CLI 1.x | 库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容 |
| 编译错误定位 | avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c | avr-gcc 7.3.0 | region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称 |
| 串口权限/设备 | ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg \| tail -20 | Linux | CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口 |
| ISP 读芯片签名 | avrdude -c usbasp -p m328p -U signature:r:-:h | avrdude 8.0 | 确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32 |
| 生成 HEX/size | avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m328p --format=avr app.elf | avr-gcc 7.3.0 / avr-size 2.40 | Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss |
| avrdude USBasp 烧录 | avrdude -c usbasp -p m328p -U flash:w:app.hex:i | avrdude 8.0 | ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验 |

## 命令 / 代码片段

```bash
# ATmega328P 常用命令片段（按本表顺序执行）
# Arduino 库管理 | Arduino CLI 1.x
arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list
# 编译错误定位 | avr-gcc 7.3.0
avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c
# 串口权限/设备 | Linux
ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg | tail -20
# ISP 读芯片签名 | avrdude 8.0
avrdude -c usbasp -p m328p -U signature:r:-:h
# 生成 HEX/size | avr-gcc 7.3.0 / avr-size 2.40
avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m328p --format=avr app.elf
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega328P 的「Arduino 库管理」往往牵涉时钟、复用与电平三处约束，ATmega328P-AU (Arduino Nano) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容。
- 边界条件：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「Arduino 库管理」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Arduino 库管理」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-atmega328p-toolchain-009](./r01-atmega328p-toolchain-009.md)

---

**上一篇**：[ATmega328P 工具链命令速查表：熔丝计算/备份（ATmega328P-PU (Ardui](./r01-atmega328p-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATm](./r01-atmega328p-wiring-001.md)
