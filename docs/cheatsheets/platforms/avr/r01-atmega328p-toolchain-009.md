---
title: "ATmega328P 工具链命令速查表：熔丝计算/备份（ATmega328P-PU (Arduino UNO R3)）"
description: "ATmega328P 工具链命令速查表：熔丝计算/备份；适用 ATmega328P-PU (Arduino UNO R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 工具链命令速查表：熔丝计算/备份（ATmega328P-PU (Arduino UNO R3)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-PU (Arduino UNO R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU (Arduino UNO R3)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **熔丝计算/备份**：命令 `avrdude -c usbasp -p m328p -U lfuse:r:lfuse.hex:h -U hfuse:r:hfuse.hex:h -U efuse:r:efuse.hex:h`；适用/版本：avrdude 8.0；说明：保存原值；改 fuse 前查计算器/datasheet；CKDIV8 默认分频。
2. **串口/ISP 权限** — 执行 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`（Linux）；操作要点：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9；备注：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看开发板/端口**：命令 `arduino-cli board list && arduino-cli board listall | grep -i avr`；适用/版本：Arduino CLI 1.x；说明：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
5. **avrdude USBasp 烧录** — 执行 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`（avrdude 8.0）；操作要点：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；执行前确认端口/目标/权限与环境变量。
6. **UPDI 下载（megaAVR 0）**：`pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`；版本边界：pymcuprog 3.x；备注：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平；失败时先看首个 error/日志，不要反复盲目重试。
7. **avrdude bootloader 烧录**：命令 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；适用/版本：avrdude 8.0；说明：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader。
8. **安装 AVR 核心** — 执行 `arduino-cli core install arduino:avr && arduino-cli core list`（Arduino CLI 1.x）；操作要点：离线环境需预装核心；第三方板卡需额外 board URL；执行前确认端口/目标/权限与环境变量。
9. **反汇编/调试**：`avr-objdump -d -S app.elf > app.lst`；版本边界：avr-objdump 2.40；备注：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR；失败时先看首个 error/日志，不要反复盲目重试。
10. **PlatformIO 编译烧录**：命令 `pio run -e uno -t upload && pio device monitor -b 115200`；适用/版本：PlatformIO Core 6.x；说明：platformio.ini 配置 board/framework/upload_port；库依赖。
11. **avrdude 读取 Flash** — 执行 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i`（avrdude 8.0）；操作要点：备份原固件；lock 位保护可能阻止读取；执行前确认端口/目标/权限与环境变量。
12. **读取/写熔丝位**：`avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；版本边界：avrdude 8.0；备注：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 熔丝计算/备份 | avrdude -c usbasp -p m328p -U lfuse:r:lfuse.hex:h -U hfuse:r:hfuse.hex:h -U efuse:r:efuse.hex:h | avrdude 8.0 | 保存原值；改 fuse 前查计算器/datasheet；CKDIV8 默认分频 |
| 串口/ISP 权限 | ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups \$USER | Linux | 用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口 |
| 串口监控 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 | 波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| avrdude USBasp 烧录 | avrdude -c usbasp -p m328p -U flash:w:app.hex:i | avrdude 8.0 | ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验 |
| UPDI 下载（megaAVR 0） | pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase | pymcuprog 3.x | megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平 |

## 命令 / 代码片段

```bash
# ATmega328P 常用命令片段（按本表顺序执行）
# 熔丝计算/备份 | avrdude 8.0
avrdude -c usbasp -p m328p -U lfuse:r:lfuse.hex:h -U hfuse:r:hfuse.hex:h -U efuse:r:efuse.hex:h
# 串口/ISP 权限 | Linux
ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER
# 串口监控 | minicom 2.9
minicom -D /dev/ttyUSB0 -b 115200
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# avrdude USBasp 烧录 | avrdude 8.0
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega328P「熔丝计算/备份」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATmega328P-PU (Arduino UNO R3) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：保存原值；改 fuse 前查计算器/datasheet；CKDIV8 默认分频。
- 边界条件：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「熔丝计算/备份」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「熔丝计算/备份」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-atmega328p-toolchain-007](./r01-atmega328p-toolchain-007.md)

---

**上一篇**：[ATmega328P 工具链命令速查表：串口/ISP 权限（ATmega328PB ·](./r01-atmega328p-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：Arduino 库管理（ATmega328P-AU (A](./r01-atmega328p-toolchain-010.md)
