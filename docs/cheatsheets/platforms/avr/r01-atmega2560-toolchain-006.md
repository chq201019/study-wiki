---
title: "ATmega2560 工具链命令速查表：安装 AVR 核心（Arduino Mega 2560 PRO）"
description: "ATmega2560 工具链命令速查表：安装 AVR 核心；适用 Arduino Mega 2560 PRO 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 PRO / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATmega2560 工具链命令速查表：安装 AVR 核心（Arduino Mega 2560 PRO）

> **适用型号/版本**：ATmega2560（代表型号：Arduino Mega 2560 PRO）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 PRO（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **安装 AVR 核心**：命令 `arduino-cli core install arduino:avr && arduino-cli core list`；适用/版本：Arduino CLI 1.x；说明：离线环境需预装核心；第三方板卡需额外 board URL。
2. **AVR 熔丝恢复** — 执行 `avrdude -c usbasp -p m328p -U lfuse:r:-:h`（USBasp / 高压编程器）；操作要点：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份；执行前确认端口/目标/权限与环境变量。
3. **烧录 bootloader**：`avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m`；版本边界：avrdude 8.0；备注：仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口/ISP 权限**：命令 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`；适用/版本：Linux；说明：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口。
5. **avrdude USBasp 烧录** — 执行 `avrdude -c usbasp -p m2560 -U flash:w:app.hex:i`（avrdude 8.0）；操作要点：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；执行前确认端口/目标/权限与环境变量。
6. **生成 HEX/size**：`avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m2560 --format=avr app.elf`；版本边界：avr-gcc 7.3.0 / avr-size 2.40；备注：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；失败时先看首个 error/日志，不要反复盲目重试。
7. **Arduino CLI 上传**：命令 `arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .`；适用/版本：Arduino CLI 1.x；说明：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同。
8. **avrdude 读取 Flash** — 执行 `avrdude -c usbasp -p m2560 -U flash:r:backup.hex:i`（avrdude 8.0）；操作要点：备份原固件；lock 位保护可能阻止读取；执行前确认端口/目标/权限与环境变量。
9. **avrdude bootloader 烧录**：`avrdude -c arduino -p m2560 -P /dev/ttyACM0 -b 115200 -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader；失败时先看首个 error/日志，不要反复盲目重试。
10. **读取/写熔丝位**：命令 `avrdude -c usbasp -p m2560 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；适用/版本：avrdude 8.0；说明：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高。
11. **PlatformIO 编译烧录** — 执行 `pio run -e uno -t upload && pio device monitor -b 115200`（PlatformIO Core 6.x）；操作要点：platformio.ini 配置 board/framework/upload_port；库依赖；执行前确认端口/目标/权限与环境变量。
12. **Arduino 库管理**：`arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；版本边界：Arduino CLI 1.x；备注：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 安装 AVR 核心 | arduino-cli core install arduino:avr && arduino-cli core list | Arduino CLI 1.x | 离线环境需预装核心；第三方板卡需额外 board URL |
| AVR 熔丝恢复 | avrdude -c usbasp -p m328p -U lfuse:r:-:h | USBasp / 高压编程器 | 误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份 |
| 烧录 bootloader | avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m | avrdude 8.0 | 仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用 |
| 串口/ISP 权限 | ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups \$USER | Linux | 用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口 |
| avrdude USBasp 烧录 | avrdude -c usbasp -p m2560 -U flash:w:app.hex:i | avrdude 8.0 | ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验 |
| 生成 HEX/size | avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m2560 --format=avr app.elf | avr-gcc 7.3.0 / avr-size 2.40 | Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss |

## 命令 / 代码片段

```bash
# ATmega2560 常用命令片段（按本表顺序执行）
# 安装 AVR 核心 | Arduino CLI 1.x
arduino-cli core install arduino:avr && arduino-cli core list
# AVR 熔丝恢复 | USBasp / 高压编程器
avrdude -c usbasp -p m328p -U lfuse:r:-:h
# 烧录 bootloader | avrdude 8.0
avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m
# 串口/ISP 权限 | Linux
ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER
# avrdude USBasp 烧录 | avrdude 8.0
avrdude -c usbasp -p m2560 -U flash:w:app.hex:i
```

## 使用与核验建议

本页聚焦 ATmega2560 的「安装 AVR 核心」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Arduino Mega 2560 PRO 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：离线环境需预装核心；第三方板卡需额外 board URL。
- 边界条件：误烧 RSTDISBL/DWEN 后 ISP 不可用，需高压编程器恢复；提前备份。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「安装 AVR 核心」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「安装 AVR 核心」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega2560 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-atmega2560-toolchain-003](./r01-atmega2560-toolchain-003.md)

---

**上一篇**：[ATmega2560 工具链命令速查表：avr-gcc 直接编译（ATmega2560-16AU](./r01-atmega2560-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 工具链命令速查表：查看开发板/端口（ATmega2560 (Arduino](./r01-atmega2560-toolchain-007.md)
