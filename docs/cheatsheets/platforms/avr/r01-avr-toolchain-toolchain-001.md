---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：设置 Lock 位（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：设置 Lock 位；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# AVR 工具链/熔丝/ISP 工具链命令速查表：设置 Lock 位（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **设置 Lock 位**：命令 `avrdude -c usbasp -p m328p -U lock:w:0xFF:m`；适用/版本：avrdude 8.0；说明：0xFF 解锁/无效保护；产品保护位与解锁流程需规划。
2. **avrdude 配置文件** — 执行 `avrdude -c usbasp -p m328p -U flash:r:test.hex:i -vvvv 2>&1 | head -40`（avrdude 8.0）；操作要点：查看通信细节/签名；接线/供电/时钟；-B 降速；执行前确认端口/目标/权限与环境变量。
3. **擦除芯片**：`avrdude -c usbasp -p m328p -e`；版本边界：avrdude 8.0；备注：擦除 Flash/EEPROM（取决于芯片）；lock 位可能限制；失败时先看首个 error/日志，不要反复盲目重试。
4. **生成 HEX**：命令 `avr-objcopy -O ihex -R .eeprom blink.elf blink.hex`；适用/版本：avr-gcc 7.3.0；说明：烧录用 .hex；需要 EEPROM 单独处理；检查 Flash 地址。
5. **USBasp 固件/跳线** — 执行 `lsusb | grep -i "16c0:05dc" || lsusb | grep -i usbasp`（Linux）；操作要点：USBasp VID/PID；3.3V/5V 跳线；目标供电；udev/权限；执行前确认端口/目标/权限与环境变量。
6. **Arduino bootloader 烧录**：`avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:blink.hex:i`；版本边界：avrdude 8.0 / Optiboot；备注：USB-TTL 接 D0/D1 交叉 + DTR 电容；先选对端口；波特率匹配 bootloader；失败时先看首个 error/日志，不要反复盲目重试。
7. **Arduino CLI 编译**：命令 `arduino-cli compile --fqbn arduino:avr:uno blink`；适用/版本：Arduino CLI 1.x / AVR Core 1.8.6；说明：FQBN 按板卡（uno/mega/nano/leonardo）；库管理/额外开发板 URL。
8. **读取 Flash 备份** — 执行 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i`（avrdude 8.0）；操作要点：改 fuse/bootloader 前备份；注意读保护 lock 位；执行前确认端口/目标/权限与环境变量。
9. **编译 C 源**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -Wall -o blink.elf blink.c`；版本边界：avr-gcc 7.3.0；备注：正确 MCU 与 F_CPU；-Os 省 Flash；链接需 -lm 时加；失败时先看首个 error/日志，不要反复盲目重试。
10. **工具链版本**：命令 `avr-gcc --version && avrdude -v | head -2`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：Arduino 自带工具链与系统包可能版本不同；统一 PATH/CI。
11. **熔丝恢复/高压编程** — 执行 `avrdude -c usbasp -p m328p -U hfuse:r:-:h`（AVR 高压编程器（HVPP/HVSP））；操作要点：RSTDISBL/DWEN/SPIEN 误烧后 ISP 失效，需高压并行/串行编程器恢复；建议先备份 fuse；执行前确认端口/目标/权限与环境变量。
12. **串口监控**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9；备注：UNO 默认 9600/115200 按代码；Leonardo 端口重置后需等待；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 设置 Lock 位 | avrdude -c usbasp -p m328p -U lock:w:0xFF:m | avrdude 8.0 | 0xFF 解锁/无效保护；产品保护位与解锁流程需规划 |
| avrdude 配置文件 | avrdude -c usbasp -p m328p -U flash:r:test.hex:i -vvvv 2>&1 \| head -40 | avrdude 8.0 | 查看通信细节/签名；接线/供电/时钟；-B 降速 |
| 擦除芯片 | avrdude -c usbasp -p m328p -e | avrdude 8.0 | 擦除 Flash/EEPROM（取决于芯片）；lock 位可能限制 |
| 生成 HEX | avr-objcopy -O ihex -R .eeprom blink.elf blink.hex | avr-gcc 7.3.0 | 烧录用 .hex；需要 EEPROM 单独处理；检查 Flash 地址 |
| USBasp 固件/跳线 | lsusb \| grep -i "16c0:05dc" \|\| lsusb \| grep -i usbasp | Linux | USBasp VID/PID；3.3V/5V 跳线；目标供电；udev/权限 |
| Arduino bootloader 烧录 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:blink.hex:i | avrdude 8.0 / Optiboot | USB-TTL 接 D0/D1 交叉 + DTR 电容；先选对端口；波特率匹配 bootloader |

## 命令 / 代码片段

```bash
# AVR 工具链/熔丝/ISP 常用命令片段（按本表顺序执行）
# 设置 Lock 位 | avrdude 8.0
avrdude -c usbasp -p m328p -U lock:w:0xFF:m
# avrdude 配置文件 | avrdude 8.0
avrdude -c usbasp -p m328p -U flash:r:test.hex:i -vvvv 2>&1 | head -40
# 擦除芯片 | avrdude 8.0
avrdude -c usbasp -p m328p -e
# 生成 HEX | avr-gcc 7.3.0
avr-objcopy -O ihex -R .eeprom blink.elf blink.hex
# USBasp 固件/跳线 | Linux
lsusb | grep -i "16c0:05dc" || lsusb | grep -i usbasp
```

## 使用与核验建议

把本表当作 AVR 工具链/熔丝/ISP 的「设置 Lock 位」检查单：硬件上先查 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：0xFF 解锁/无效保护；产品保护位与解锁流程需规划。
- 边界条件：查看通信细节/签名；接线/供电/时钟；-B 降速。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「设置 Lock 位」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「设置 Lock 位」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-avr-toolchain-toolchain-002](./r01-avr-toolchain-toolchain-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中](./r01-avr-toolchain-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 工具链命令速查表：Arduino CLI 编译（Arduino U](./r01-avr-toolchain-toolchain-002.md)
