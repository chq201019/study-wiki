---
title: "其他 AVR 工具链命令速查表：反汇编/调试（AT90USB1286）"
description: "其他 AVR 工具链命令速查表：反汇编/调试；适用 AT90USB1286 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：反汇编/调试（AT90USB1286）

> **适用型号/版本**：其他 AVR（代表型号：AT90USB1286）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT90USB1286（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **反汇编/调试**：命令 `avr-objdump -d -S app.elf > app.lst`；适用/版本：avr-objdump 2.40；说明：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
2. **生成 HEX/size** — 执行 `avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf`（avr-gcc 7.3.0 / avr-size 2.40）；操作要点：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；执行前确认端口/目标/权限与环境变量。
3. **avrdude USBasp 烧录**：`avrdude -c usbasp -p m4809 -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看开发板/端口**：命令 `arduino-cli board list && arduino-cli board listall | grep -i avr`；适用/版本：Arduino CLI 1.x；说明：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
5. **UPDI 下载（megaAVR 0）** — 执行 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`（pymcuprog 3.x）；操作要点：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平；执行前确认端口/目标/权限与环境变量。
6. **avr-gcc 直接编译**：`avr-gcc -mmcu=m4809 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`；版本边界：avr-gcc 7.3.0；备注：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）；失败时先看首个 error/日志，不要反复盲目重试。
7. **编译错误定位**：命令 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称。
8. **串口监控** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9）；操作要点：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
9. **Arduino 库管理**：`arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；版本边界：Arduino CLI 1.x；备注：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口/ISP 权限**：命令 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`；适用/版本：Linux；说明：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口。
11. **Arduino CLI 上传** — 执行 `arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`（Arduino CLI 1.x）；操作要点：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；执行前确认端口/目标/权限与环境变量。
12. **ESP/无线模块调试**：`pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；版本边界：PlatformIO / minicom；备注：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 反汇编/调试 | avr-objdump -d -S app.elf > app.lst | avr-objdump 2.40 | 查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR |
| 生成 HEX/size | avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf | avr-gcc 7.3.0 / avr-size 2.40 | Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss |
| avrdude USBasp 烧录 | avrdude -c usbasp -p m4809 -U flash:w:app.hex:i | avrdude 8.0 | ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验 |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| UPDI 下载（megaAVR 0） | pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase | pymcuprog 3.x | megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平 |
| avr-gcc 直接编译 | avr-gcc -mmcu=m4809 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c | avr-gcc 7.3.0 | MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz） |

## 命令 / 代码片段

```bash
# 其他 AVR 常用命令片段（按本表顺序执行）
# 反汇编/调试 | avr-objdump 2.40
avr-objdump -d -S app.elf > app.lst
# 生成 HEX/size | avr-gcc 7.3.0 / avr-size 2.40
avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf
# avrdude USBasp 烧录 | avrdude 8.0
avrdude -c usbasp -p m4809 -U flash:w:app.hex:i
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# UPDI 下载（megaAVR 0） | pymcuprog 3.x
pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立其他 AVR「反汇编/调试」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 AT90USB1286 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
- 边界条件：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「反汇编/调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「反汇编/调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-avr-other-toolchain-007](./r01-avr-other-toolchain-007.md)

---

**上一篇**：[其他 AVR 工具链命令速查表：Arduino CLI 编译（ATmega32A](./r01-avr-other-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 工具链命令速查表：Arduino CLI 上传（ATmega16/32](./r01-avr-other-toolchain-006.md)
