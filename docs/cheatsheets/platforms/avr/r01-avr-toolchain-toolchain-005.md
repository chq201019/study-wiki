---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：UPDI 烧录（megaAVR 0）（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：UPDI 烧录（megaAVR 0）；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：UPDI 烧录（megaAVR 0）（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UPDI 烧录（megaAVR 0）**：命令 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f blink.hex --erase`；适用/版本：pymcuprog 3.x / Microchip；说明：UPDI 单线；串口适配需电阻/电平；AVRISP/AVRDUDE 不支持 UPDI。
2. **Arduino CLI 上传** — 执行 `arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno blink`（Arduino CLI 1.x）；操作要点：UNO 是 USB 转串口；Leonardo/Micro 是原生 USB CDC；端口不同；执行前确认端口/目标/权限与环境变量。
3. **Arduino as ISP**：`avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i`；版本边界：avrdude 8.0；备注：Arduino 烧 ArduinoISP 固件；RESET 接目标 RESET；10uF 电容防自动复位；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyUSB0 -b 115200`；适用/版本：minicom 2.9；说明：UNO 默认 9600/115200 按代码；Leonardo 端口重置后需等待；退出 Ctrl+A Ctrl+Q。
5. **Arduino CLI 板卡列表** — 执行 `arduino-cli board list`（Arduino CLI 1.x）；操作要点：识别端口/板型；Leonardo 原生 USB 与 UNO 串口区别；驱动；执行前确认端口/目标/权限与环境变量。
6. **读取熔丝位**：`avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；版本边界：avrdude 8.0；备注：先备份原值；CKDIV8/BOOTSZ/BODLEVEL 等含义查 datasheet/fuse 计算器；失败时先看首个 error/日志，不要反复盲目重试。
7. **USBasp 烧录**：命令 `avrdude -c usbasp -p m328p -P usb -U flash:w:blink.hex:i`；适用/版本：avrdude 8.0；说明：接线 MOSI/MISO/SCK/RESET/VCC/GND；目标供电 5V/3.3V；降速 -B 8 可选。
8. **Arduino bootloader 烧录** — 执行 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:blink.hex:i`（avrdude 8.0 / Optiboot）；操作要点：USB-TTL 接 D0/D1 交叉 + DTR 电容；先选对端口；波特率匹配 bootloader；执行前确认端口/目标/权限与环境变量。
9. **读取 Flash 备份**：`avrdude -c usbasp -p m328p -U flash:r:backup.hex:i`；版本边界：avrdude 8.0；备注：改 fuse/bootloader 前备份；注意读保护 lock 位；失败时先看首个 error/日志，不要反复盲目重试。
10. **生成 HEX**：命令 `avr-objcopy -O ihex -R .eeprom blink.elf blink.hex`；适用/版本：avr-gcc 7.3.0；说明：烧录用 .hex；需要 EEPROM 单独处理；检查 Flash 地址。
11. **错误排查** — 执行 `avrdude -c usbasp -p m328p -vvvv -U flash:r:test.hex:i`（avrdude 8.0）；操作要点：-vvvv 查看通信细节；目标供电/线序/时钟/芯片签名；不要盲目改 fuse；执行前确认端口/目标/权限与环境变量。
12. **写熔丝位**：`avrdude -c usbasp -p m328p -U lfuse:w:0xFF:m -U hfuse:w:0xD9:m -U efuse:w:0xFD:m`；版本边界：avrdude 8.0；备注：示例值仅对应 ATmega328P 16MHz 外部晶振配置，务必按目标核对；写错可能锁 ISP/砖；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| UPDI 烧录（megaAVR 0） | pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f blink.hex --erase | pymcuprog 3.x / Microchip | UPDI 单线；串口适配需电阻/电平；AVRISP/AVRDUDE 不支持 UPDI |
| Arduino CLI 上传 | arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno blink | Arduino CLI 1.x | UNO 是 USB 转串口；Leonardo/Micro 是原生 USB CDC；端口不同 |
| Arduino as ISP | avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i | avrdude 8.0 | Arduino 烧 ArduinoISP 固件；RESET 接目标 RESET；10uF 电容防自动复位 |
| 串口监控 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 | UNO 默认 9600/115200 按代码；Leonardo 端口重置后需等待；退出 Ctrl+A Ctrl+Q |
| Arduino CLI 板卡列表 | arduino-cli board list | Arduino CLI 1.x | 识别端口/板型；Leonardo 原生 USB 与 UNO 串口区别；驱动 |
| 读取熔丝位 | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | avrdude 8.0 | 先备份原值；CKDIV8/BOOTSZ/BODLEVEL 等含义查 datasheet/fuse 计算器 |

## 命令 / 代码片段

```bash
# AVR 工具链/熔丝/ISP 常用命令片段（按本表顺序执行）
# UPDI 烧录（megaAVR 0） | pymcuprog 3.x / Microchip
pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f blink.hex --erase
# Arduino CLI 上传 | Arduino CLI 1.x
arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno blink
# Arduino as ISP | avrdude 8.0
avrdude -c stk500v1 -P /dev/ttyUSB0 -b 19200 -p m328p -U flash:w:blink.hex:i
# 串口监控 | minicom 2.9
minicom -D /dev/ttyUSB0 -b 115200
# Arduino CLI 板卡列表 | Arduino CLI 1.x
arduino-cli board list
```

## 使用与核验建议

排查 AVR 工具链/熔丝/ISP 的「UPDI 烧录（megaAVR 0）」问题时，先对照本表确认 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：UPDI 单线；串口适配需电阻/电平；AVRISP/AVRDUDE 不支持 UPDI。
- 边界条件：UNO 是 USB 转串口；Leonardo/Micro 是原生 USB CDC；端口不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「UPDI 烧录（megaAVR 0）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UPDI 烧录（megaAVR 0）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-avr-toolchain-toolchain-004](./r01-avr-toolchain-toolchain-004.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：工具链版本（Arduino UNO / Nano](./r01-avr-toolchain-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：USBasp 烧录（Arduino UNO /](./r01-avr-toolchain-toolchain-006.md)
