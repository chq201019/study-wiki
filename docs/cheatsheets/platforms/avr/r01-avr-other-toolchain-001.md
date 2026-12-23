---
title: "其他 AVR 工具链命令速查表：Arduino 库管理（ATmega16/32）"
description: "其他 AVR 工具链命令速查表：Arduino 库管理；适用 ATmega16/32 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega16/32 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：Arduino 库管理（ATmega16/32）

> **适用型号/版本**：其他 AVR（代表型号：ATmega16/32）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega16/32（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Arduino 库管理**：命令 `arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；适用/版本：Arduino CLI 1.x；说明：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容。
2. **avrdude bootloader 烧录** — 执行 `avrdude -c arduino -p m4809 -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`（avrdude 8.0）；操作要点：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader；执行前确认端口/目标/权限与环境变量。
3. **Arduino CLI 上传**：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x；备注：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **AVR 熔丝恢复**：命令 `avrdude -c usbasp -p m328p -U lfuse:r:-:h`；适用/版本：USBasp / 高压编程器；说明：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份。
5. **查看开发板/端口** — 执行 `arduino-cli board list && arduino-cli board listall | grep -i avr`（Arduino CLI 1.x）；操作要点：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动；执行前确认端口/目标/权限与环境变量。
6. **串口监控**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9；备注：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
7. **UPDI 下载（megaAVR 0）**：命令 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`；适用/版本：pymcuprog 3.x；说明：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平。
8. **avrdude 读取 Flash** — 执行 `avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i`（avrdude 8.0）；操作要点：备份原固件；lock 位保护可能阻止读取；执行前确认端口/目标/权限与环境变量。
9. **烧录 bootloader**：`avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m`；版本边界：avrdude 8.0；备注：仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用；失败时先看首个 error/日志，不要反复盲目重试。
10. **反汇编/调试**：命令 `avr-objdump -d -S app.elf > app.lst`；适用/版本：avr-objdump 2.40；说明：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
11. **串口/ISP 权限** — 执行 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`（Linux）；操作要点：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口；执行前确认端口/目标/权限与环境变量。
12. **avr-gcc 直接编译**：`avr-gcc -mmcu=m4809 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`；版本边界：avr-gcc 7.3.0；备注：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Arduino 库管理 | arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list | Arduino CLI 1.x | 库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容 |
| avrdude bootloader 烧录 | avrdude -c arduino -p m4809 -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | avrdude 8.0 | USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader |
| Arduino CLI 上传 | arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno . | Arduino CLI 1.x | UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同 |
| AVR 熔丝恢复 | avrdude -c usbasp -p m328p -U lfuse:r:-:h | USBasp / 高压编程器 | 误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份 |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| 串口监控 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 | 波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q |

## 命令 / 代码片段

```bash
# 其他 AVR 常用命令片段（按本表顺序执行）
# Arduino 库管理 | Arduino CLI 1.x
arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list
# avrdude bootloader 烧录 | avrdude 8.0
avrdude -c arduino -p m4809 -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
# Arduino CLI 上传 | Arduino CLI 1.x
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .
# AVR 熔丝恢复 | USBasp / 高压编程器
avrdude -c usbasp -p m328p -U lfuse:r:-:h
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
```

## 使用与核验建议

在 ATmega16/32 上落实「Arduino 库管理」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容。
- 边界条件：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「Arduino 库管理」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Arduino 库管理」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[其他 AVR 移植/验证速查表：从 ATmega328P 迁到 RP2040：DMA 与缓冲（A](./r01-avr-other-porting-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 工具链命令速查表：avrdude 读取 Flash（ATmega1284P · R](./r01-avr-other-toolchain-002.md)
