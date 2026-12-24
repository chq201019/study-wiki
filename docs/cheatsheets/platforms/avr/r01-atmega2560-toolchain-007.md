---
title: "ATmega2560 工具链命令速查表：查看开发板/端口（ATmega2560 (Arduino Mega 2560 R3)）"
description: "ATmega2560 工具链命令速查表：查看开发板/端口；适用 ATmega2560 (Arduino Mega 2560 R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560 (Arduino Mega 2560 R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATmega2560 工具链命令速查表：查看开发板/端口（ATmega2560 (Arduino Mega 2560 R3)）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560 (Arduino Mega 2560 R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560 (Arduino Mega 2560 R3)（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看开发板/端口**：命令 `arduino-cli board list && arduino-cli board listall | grep -i avr`；适用/版本：Arduino CLI 1.x；说明：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
2. **Arduino CLI 上传** — 执行 `arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .`（Arduino CLI 1.x）；操作要点：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；执行前确认端口/目标/权限与环境变量。
3. **ESP/无线模块调试**：`pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；版本边界：PlatformIO / minicom；备注：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口/ISP 权限**：命令 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`；适用/版本：Linux；说明：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口。
5. **avrdude USBasp 烧录** — 执行 `avrdude -c usbasp -p m2560 -U flash:w:app.hex:i`（avrdude 8.0）；操作要点：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；执行前确认端口/目标/权限与环境变量。
6. **清理/重编**：`rm -rf build .pio && pio run -e uno`；版本边界：PlatformIO；备注：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现；失败时先看首个 error/日志，不要反复盲目重试。
7. **PlatformIO 编译烧录**：命令 `pio run -e uno -t upload && pio device monitor -b 115200`；适用/版本：PlatformIO Core 6.x；说明：platformio.ini 配置 board/framework/upload_port；库依赖。
8. **安装 AVR 核心** — 执行 `arduino-cli core install arduino:avr && arduino-cli core list`（Arduino CLI 1.x）；操作要点：离线环境需预装核心；第三方板卡需额外 board URL；执行前确认端口/目标/权限与环境变量。
9. **读取/写熔丝位**：`avrdude -c usbasp -p m2560 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；版本边界：avrdude 8.0；备注：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；失败时先看首个 error/日志，不要反复盲目重试。
10. **编译错误定位**：命令 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称。
11. **avr-gcc 直接编译** — 执行 `avr-gcc -mmcu=m2560 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`（avr-gcc 7.3.0）；操作要点：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）；执行前确认端口/目标/权限与环境变量。
12. **反汇编/调试**：`avr-objdump -d -S app.elf > app.lst`；版本边界：avr-objdump 2.40；备注：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| Arduino CLI 上传 | arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno . | Arduino CLI 1.x | UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同 |
| ESP/无线模块调试 | pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600 | PlatformIO / minicom | AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流 |
| 串口/ISP 权限 | ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups \$USER | Linux | 用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口 |
| avrdude USBasp 烧录 | avrdude -c usbasp -p m2560 -U flash:w:app.hex:i | avrdude 8.0 | ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验 |
| 清理/重编 | rm -rf build .pio && pio run -e uno | PlatformIO | 缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现 |

## 命令 / 代码片段

```bash
# ATmega2560 常用命令片段（按本表顺序执行）
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# Arduino CLI 上传 | Arduino CLI 1.x
arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .
# ESP/无线模块调试 | PlatformIO / minicom
pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600
# 串口/ISP 权限 | Linux
ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER
# avrdude USBasp 烧录 | avrdude 8.0
avrdude -c usbasp -p m2560 -U flash:w:app.hex:i
```

## 使用与核验建议

用于 ATmega2560 项目评审时，可按「查看开发板/端口」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega2560 (Arduino Mega 2560 R3) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
- 边界条件：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「查看开发板/端口」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看开发板/端口」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-atmega2560-toolchain-005](./r01-atmega2560-toolchain-005.md)

---

**上一篇**：[ATmega2560 工具链命令速查表：安装 AVR 核心（Arduino Mega 2560](./r01-atmega2560-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 模块接线速查表：MPU6050（3.3V 模块）（ATmega2560 (](./r01-atmega2560-wiring-001.md)
