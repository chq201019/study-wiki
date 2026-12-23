---
title: "ATmega328P 工具链命令速查表：反汇编/调试（Pro Mini 3.3V/5V）"
description: "ATmega328P 工具链命令速查表：反汇编/调试；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 工具链命令速查表：反汇编/调试（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **反汇编/调试**：命令 `avr-objdump -d -S app.elf > app.lst`；适用/版本：avr-objdump 2.40；说明：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
2. **Arduino CLI 编译** — 执行 `arduino-cli compile --fqbn arduino:avr:uno .`（Arduino CLI 1.x / AVR Core 1.8.6）；操作要点：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；执行前确认端口/目标/权限与环境变量。
3. **编译错误定位**：`avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；版本边界：avr-gcc 7.3.0；备注：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称；失败时先看首个 error/日志，不要反复盲目重试。
4. **清理/重编**：命令 `rm -rf build .pio && pio run -e uno`；适用/版本：PlatformIO；说明：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现。
5. **Arduino 库管理** — 执行 `arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`（Arduino CLI 1.x）；操作要点：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；执行前确认端口/目标/权限与环境变量。
6. **Arduino 核心版本**：`arduino-cli core list && arduino-cli board details -b arduino:avr:uno`；版本边界：Arduino CLI 1.x；备注：确认 AVR Core 1.8.6；FQBN/上传参数；库版本锁定；失败时先看首个 error/日志，不要反复盲目重试。
7. **ESP/无线模块调试**：命令 `pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；适用/版本：PlatformIO / minicom；说明：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流。
8. **串口权限/设备** — 执行 `ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg | tail -20`（Linux）；操作要点：CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口；执行前确认端口/目标/权限与环境变量。
9. **生成 HEX/size**：`avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m328p --format=avr app.elf`；版本边界：avr-gcc 7.3.0 / avr-size 2.40；备注：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口/ISP 权限**：命令 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`；适用/版本：Linux；说明：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口。
11. **avr-gcc 直接编译** — 执行 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`（avr-gcc 7.3.0）；操作要点：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）；执行前确认端口/目标/权限与环境变量。
12. **Arduino CLI 上传**：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x；备注：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 反汇编/调试 | avr-objdump -d -S app.elf > app.lst | avr-objdump 2.40 | 查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR |
| Arduino CLI 编译 | arduino-cli compile --fqbn arduino:avr:uno . | Arduino CLI 1.x / AVR Core 1.8.6 | FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定 |
| 编译错误定位 | avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c | avr-gcc 7.3.0 | region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称 |
| 清理/重编 | rm -rf build .pio && pio run -e uno | PlatformIO | 缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现 |
| Arduino 库管理 | arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list | Arduino CLI 1.x | 库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容 |
| Arduino 核心版本 | arduino-cli core list && arduino-cli board details -b arduino:avr:uno | Arduino CLI 1.x | 确认 AVR Core 1.8.6；FQBN/上传参数；库版本锁定 |

## 命令 / 代码片段

```bash
# ATmega328P 常用命令片段（按本表顺序执行）
# 反汇编/调试 | avr-objdump 2.40
avr-objdump -d -S app.elf > app.lst
# Arduino CLI 编译 | Arduino CLI 1.x / AVR Core 1.8.6
arduino-cli compile --fqbn arduino:avr:uno .
# 编译错误定位 | avr-gcc 7.3.0
avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c
# 清理/重编 | PlatformIO
rm -rf build .pio && pio run -e uno
# Arduino 库管理 | Arduino CLI 1.x
arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list
```

## 使用与核验建议

用于 ATmega328P 项目评审时，可按「反汇编/调试」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Pro Mini 3.3V/5V 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
- 边界条件：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「反汇编/调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「反汇编/调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-atmega328p-toolchain-003](./r01-atmega328p-toolchain-003.md)

---

**上一篇**：[ATmega328P 工具链命令速查表：AVR 熔丝恢复（ATmega328P-AU (Ardu](./r01-atmega328p-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：串口/ISP 权限（ATmega328PB ·](./r01-atmega328p-toolchain-008.md)
