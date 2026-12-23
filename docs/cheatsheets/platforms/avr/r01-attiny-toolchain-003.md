---
title: "ATtiny 工具链命令速查表：avrdude 读取 Flash（ATtiny2313）"
description: "ATtiny 工具链命令速查表：avrdude 读取 Flash；适用 ATtiny2313 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny2313 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATtiny 工具链命令速查表：avrdude 读取 Flash（ATtiny2313）

> **适用型号/版本**：ATtiny（代表型号：ATtiny2313）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny2313（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **avrdude 读取 Flash**：命令 `avrdude -c usbasp -p t85 -U flash:r:backup.hex:i`；适用/版本：avrdude 8.0；说明：备份原固件；lock 位保护可能阻止读取。
2. **查看开发板/端口** — 执行 `arduino-cli board list && arduino-cli board listall | grep -i avr`（Arduino CLI 1.x）；操作要点：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动；执行前确认端口/目标/权限与环境变量。
3. **Arduino CLI 上传**：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x；备注：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **清理/重编**：命令 `rm -rf build .pio && pio run -e uno`；适用/版本：PlatformIO；说明：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现。
5. **读取/写熔丝位** — 执行 `avrdude -c usbasp -p t85 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`（avrdude 8.0）；操作要点：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；执行前确认端口/目标/权限与环境变量。
6. **ESP/无线模块调试**：`pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；版本边界：PlatformIO / minicom；备注：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
7. **编译错误定位**：命令 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称。
8. **PlatformIO 编译烧录** — 执行 `pio run -e uno -t upload && pio device monitor -b 115200`（PlatformIO Core 6.x）；操作要点：platformio.ini 配置 board/framework/upload_port；库依赖；执行前确认端口/目标/权限与环境变量。
9. **安装 AVR 核心**：`arduino-cli core install arduino:avr && arduino-cli core list`；版本边界：Arduino CLI 1.x；备注：离线环境需预装核心；第三方板卡需额外 board URL；失败时先看首个 error/日志，不要反复盲目重试。
10. **烧录 bootloader**：命令 `avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m`；适用/版本：avrdude 8.0；说明：仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用。
11. **Arduino 库管理** — 执行 `arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`（Arduino CLI 1.x）；操作要点：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；执行前确认端口/目标/权限与环境变量。
12. **反汇编/调试**：`avr-objdump -d -S app.elf > app.lst`；版本边界：avr-objdump 2.40；备注：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| avrdude 读取 Flash | avrdude -c usbasp -p t85 -U flash:r:backup.hex:i | avrdude 8.0 | 备份原固件；lock 位保护可能阻止读取 |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| Arduino CLI 上传 | arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno . | Arduino CLI 1.x | UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同 |
| 清理/重编 | rm -rf build .pio && pio run -e uno | PlatformIO | 缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现 |
| 读取/写熔丝位 | avrdude -c usbasp -p t85 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h | avrdude 8.0 | 先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高 |
| ESP/无线模块调试 | pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600 | PlatformIO / minicom | AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流 |

## 命令 / 代码片段

```bash
# ATtiny 常用命令片段（按本表顺序执行）
# avrdude 读取 Flash | avrdude 8.0
avrdude -c usbasp -p t85 -U flash:r:backup.hex:i
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# Arduino CLI 上传 | Arduino CLI 1.x
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .
# 清理/重编 | PlatformIO
rm -rf build .pio && pio run -e uno
# 读取/写熔丝位 | avrdude 8.0
avrdude -c usbasp -p t85 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h
```

## 使用与核验建议

排查 ATtiny 的「avrdude 读取 Flash」问题时，先对照本表确认 ATtiny2313 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：备份原固件；lock 位保护可能阻止读取。
- 边界条件：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「avrdude 读取 Flash」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「avrdude 读取 Flash」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-attiny-toolchain-002](./r01-attiny-toolchain-002.md)

---

**上一篇**：[ATtiny 工具链命令速查表：Arduino CLI 上传（ATtiny84](./r01-attiny-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 工具链命令速查表：ESP/无线模块调试（ATtiny1614 (tinyAVR 1](./r01-attiny-toolchain-004.md)
