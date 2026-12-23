---
title: "ATmega32U4 工具链命令速查表：清理/重编（Arduino Micro）"
description: "ATmega32U4 工具链命令速查表：清理/重编；适用 Arduino Micro 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Micro / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATmega32U4 工具链命令速查表：清理/重编（Arduino Micro）

> **适用型号/版本**：ATmega32U4（代表型号：Arduino Micro）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Micro（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **清理/重编**：命令 `rm -rf build .pio && pio run -e uno`；适用/版本：PlatformIO；说明：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现。
2. **avrdude USBasp 烧录** — 执行 `avrdude -c usbasp -p m32u4 -U flash:w:app.hex:i`（avrdude 8.0）；操作要点：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；执行前确认端口/目标/权限与环境变量。
3. **Arduino CLI 编译**：`arduino-cli compile --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x / AVR Core 1.8.6；备注：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；失败时先看首个 error/日志，不要反复盲目重试。
4. **PlatformIO 编译烧录**：命令 `pio run -e uno -t upload && pio device monitor -b 115200`；适用/版本：PlatformIO Core 6.x；说明：platformio.ini 配置 board/framework/upload_port；库依赖。
5. **avrdude 读取 Flash** — 执行 `avrdude -c usbasp -p m32u4 -U flash:r:backup.hex:i`（avrdude 8.0）；操作要点：备份原固件；lock 位保护可能阻止读取；执行前确认端口/目标/权限与环境变量。
6. **Arduino 库管理**：`arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；版本边界：Arduino CLI 1.x；备注：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；失败时先看首个 error/日志，不要反复盲目重试。
7. **UPDI 下载（megaAVR 0）**：命令 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`；适用/版本：pymcuprog 3.x；说明：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平。
8. **查看开发板/端口** — 执行 `arduino-cli board list && arduino-cli board listall | grep -i avr`（Arduino CLI 1.x）；操作要点：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动；执行前确认端口/目标/权限与环境变量。
9. **读取/写熔丝位**：`avrdude -c usbasp -p m32u4 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；版本边界：avrdude 8.0；备注：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；失败时先看首个 error/日志，不要反复盲目重试。
10. **ESP/无线模块调试**：命令 `pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；适用/版本：PlatformIO / minicom；说明：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流。
11. **生成 HEX/size** — 执行 `avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m32u4 --format=avr app.elf`（avr-gcc 7.3.0 / avr-size 2.40）；操作要点：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；执行前确认端口/目标/权限与环境变量。
12. **串口/ISP 权限**：`ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`；版本边界：Linux；备注：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 清理/重编 | rm -rf build .pio && pio run -e uno | PlatformIO | 缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现 |
| avrdude USBasp 烧录 | avrdude -c usbasp -p m32u4 -U flash:w:app.hex:i | avrdude 8.0 | ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验 |
| Arduino CLI 编译 | arduino-cli compile --fqbn arduino:avr:uno . | Arduino CLI 1.x / AVR Core 1.8.6 | FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定 |
| PlatformIO 编译烧录 | pio run -e uno -t upload && pio device monitor -b 115200 | PlatformIO Core 6.x | platformio.ini 配置 board/framework/upload_port；库依赖 |
| avrdude 读取 Flash | avrdude -c usbasp -p m32u4 -U flash:r:backup.hex:i | avrdude 8.0 | 备份原固件；lock 位保护可能阻止读取 |
| Arduino 库管理 | arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list | Arduino CLI 1.x | 库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容 |

## 命令 / 代码片段

```bash
# ATmega32U4 常用命令片段（按本表顺序执行）
# 清理/重编 | PlatformIO
rm -rf build .pio && pio run -e uno
# avrdude USBasp 烧录 | avrdude 8.0
avrdude -c usbasp -p m32u4 -U flash:w:app.hex:i
# Arduino CLI 编译 | Arduino CLI 1.x / AVR Core 1.8.6
arduino-cli compile --fqbn arduino:avr:uno .
# PlatformIO 编译烧录 | PlatformIO Core 6.x
pio run -e uno -t upload && pio device monitor -b 115200
# avrdude 读取 Flash | avrdude 8.0
avrdude -c usbasp -p m32u4 -U flash:r:backup.hex:i
```

## 使用与核验建议

本表用于 ATmega32U4 的「清理/重编」核对：先确认供电/共地与 Arduino Micro 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现。
- 边界条件：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「清理/重编」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：工具链命令 / r01-atmega32u4-toolchain-004](./r01-atmega32u4-toolchain-004.md)

---

**上一篇**：[ATmega32U4 工具链命令速查表：清理/重编（ATmega32U4 (Arduino Le](./r01-atmega32u4-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 工具链命令速查表：清理/重编（Pro Micro (ATmega32U4)](./r01-atmega32u4-toolchain-003.md)
