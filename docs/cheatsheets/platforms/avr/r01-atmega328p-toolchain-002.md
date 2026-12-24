---
title: "ATmega328P 工具链命令速查表：串口权限/设备（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 工具链命令速查表：串口权限/设备；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 工具链命令速查表：串口权限/设备（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口权限/设备**：命令 `ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg | tail -20`；适用/版本：Linux；说明：CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口。
2. **PlatformIO 编译烧录** — 执行 `pio run -e uno -t upload && pio device monitor -b 115200`（PlatformIO Core 6.x）；操作要点：platformio.ini 配置 board/framework/upload_port；库依赖；执行前确认端口/目标/权限与环境变量。
3. **读取/写熔丝位**：`avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；版本边界：avrdude 8.0；备注：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；失败时先看首个 error/日志，不要反复盲目重试。
4. **ISP 读芯片签名**：命令 `avrdude -c usbasp -p m328p -U signature:r:-:h`；适用/版本：avrdude 8.0；说明：确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32。
5. **串口/ISP 权限** — 执行 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`（Linux）；操作要点：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口；执行前确认端口/目标/权限与环境变量。
6. **编译错误定位**：`avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；版本边界：avr-gcc 7.3.0；备注：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称；失败时先看首个 error/日志，不要反复盲目重试。
7. **安装 AVR 核心**：命令 `arduino-cli core install arduino:avr && arduino-cli core list`；适用/版本：Arduino CLI 1.x；说明：离线环境需预装核心；第三方板卡需额外 board URL。
8. **Arduino CLI 上传** — 执行 `arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`（Arduino CLI 1.x）；操作要点：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；执行前确认端口/目标/权限与环境变量。
9. **avrdude bootloader 烧录**：`avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口监控**：命令 `minicom -D /dev/ttyUSB0 -b 115200`；适用/版本：minicom 2.9；说明：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q。
11. **Arduino 核心版本** — 执行 `arduino-cli core list && arduino-cli board details -b arduino:avr:uno`（Arduino CLI 1.x）；操作要点：确认 AVR Core 1.8.6；FQBN/上传参数；库版本锁定；执行前确认端口/目标/权限与环境变量。
12. **Arduino 库管理**：`arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；版本边界：Arduino CLI 1.x；备注：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 串口权限/设备 | ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg \| tail -20 | Linux | CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口 |
| PlatformIO 编译烧录 | pio run -e uno -t upload && pio device monitor -b 115200 | PlatformIO Core 6.x | platformio.ini 配置 board/framework/upload_port；库依赖 |
| 读取/写熔丝位 | avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h | avrdude 8.0 | 先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高 |
| ISP 读芯片签名 | avrdude -c usbasp -p m328p -U signature:r:-:h | avrdude 8.0 | 确认 1E 95 0F（ATmega328P）；接线/供电/降速 -B 32 |
| 串口/ISP 权限 | ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups \$USER | Linux | 用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口 |
| 编译错误定位 | avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c | avr-gcc 7.3.0 | region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称 |

## 命令 / 代码片段

```bash
# ATmega328P 常用命令片段（按本表顺序执行）
# 串口权限/设备 | Linux
ls -l /dev/ttyUSB* /dev/ttyACM* && dmesg | tail -20
# PlatformIO 编译烧录 | PlatformIO Core 6.x
pio run -e uno -t upload && pio device monitor -b 115200
# 读取/写熔丝位 | avrdude 8.0
avrdude -c usbasp -p m328p -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h
# ISP 读芯片签名 | avrdude 8.0
avrdude -c usbasp -p m328p -U signature:r:-:h
# 串口/ISP 权限 | Linux
ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega328P 的「串口权限/设备」往往牵涉时钟、复用与电平三处约束，ATmega328P-AU (Arduino Nano) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：CH340/FT232 驱动；组 dialout；ModemManager 可能占用串口。
- 边界条件：platformio.ini 配置 board/framework/upload_port；库依赖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「串口权限/设备」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口权限/设备」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ATmega328P 工具链命令速查表：PlatformIO 编译烧录（ATmega328P-P](./r01-atmega328p-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 工具链命令速查表：UPDI 下载（megaAVR 0）（Pro Mini](./r01-atmega328p-toolchain-003.md)
