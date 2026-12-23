---
title: "其他 AVR 工具链命令速查表：avr-gcc 直接编译（ATmega1284P）"
description: "其他 AVR 工具链命令速查表：avr-gcc 直接编译；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：avr-gcc 直接编译（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **avr-gcc 直接编译**：命令 `avr-gcc -mmcu=m4809 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）。
2. **生成 HEX/size** — 执行 `avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf`（avr-gcc 7.3.0 / avr-size 2.40）；操作要点：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；执行前确认端口/目标/权限与环境变量。
3. **ESP/无线模块调试**：`pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600`；版本边界：PlatformIO / minicom；备注：AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看开发板/端口**：命令 `arduino-cli board list && arduino-cli board listall | grep -i avr`；适用/版本：Arduino CLI 1.x；说明：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
5. **安装 AVR 核心** — 执行 `arduino-cli core install arduino:avr && arduino-cli core list`（Arduino CLI 1.x）；操作要点：离线环境需预装核心；第三方板卡需额外 board URL；执行前确认端口/目标/权限与环境变量。
6. **串口监控**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9；备注：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
7. **Arduino CLI 上传**：命令 `arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；适用/版本：Arduino CLI 1.x；说明：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同。
8. **PlatformIO 编译烧录** — 执行 `pio run -e uno -t upload && pio device monitor -b 115200`（PlatformIO Core 6.x）；操作要点：platformio.ini 配置 board/framework/upload_port；库依赖；执行前确认端口/目标/权限与环境变量。
9. **清理/重编**：`rm -rf build .pio && pio run -e uno`；版本边界：PlatformIO；备注：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现；失败时先看首个 error/日志，不要反复盲目重试。
10. **反汇编/调试**：命令 `avr-objdump -d -S app.elf > app.lst`；适用/版本：avr-objdump 2.40；说明：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
11. **读取/写熔丝位** — 执行 `avrdude -c usbasp -p m4809 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`（avrdude 8.0）；操作要点：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；执行前确认端口/目标/权限与环境变量。
12. **Arduino CLI 编译**：`arduino-cli compile --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x / AVR Core 1.8.6；备注：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| avr-gcc 直接编译 | avr-gcc -mmcu=m4809 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c | avr-gcc 7.3.0 | MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz） |
| 生成 HEX/size | avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf | avr-gcc 7.3.0 / avr-size 2.40 | Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss |
| ESP/无线模块调试 | pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600 | PlatformIO / minicom | AVR 5V UART 接 3.3V 无线模块需分压/电平转换；供电峰值电流 |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| 安装 AVR 核心 | arduino-cli core install arduino:avr && arduino-cli core list | Arduino CLI 1.x | 离线环境需预装核心；第三方板卡需额外 board URL |
| 串口监控 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 | 波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q |

## 命令 / 代码片段

```bash
# 其他 AVR 常用命令片段（按本表顺序执行）
# avr-gcc 直接编译 | avr-gcc 7.3.0
avr-gcc -mmcu=m4809 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c
# 生成 HEX/size | avr-gcc 7.3.0 / avr-size 2.40
avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf
# ESP/无线模块调试 | PlatformIO / minicom
pio device monitor -b 115200 && minicom -D /dev/ttyUSB0 -b 9600
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# 安装 AVR 核心 | Arduino CLI 1.x
arduino-cli core install arduino:avr && arduino-cli core list
```

## 使用与核验建议

本表用于其他 AVR 的「avr-gcc 直接编译」核对：先确认供电/共地与 ATmega1284P 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）。
- 边界条件：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「avr-gcc 直接编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「avr-gcc 直接编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-avr-other-toolchain-002](./r01-avr-other-toolchain-002.md)

---

**上一篇**：[其他 AVR 工具链命令速查表：Arduino CLI 上传（ATmega16/32](./r01-avr-other-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 工具链命令速查表：烧录 bootloader（ATmega4809 (megaAV](./r01-avr-other-toolchain-008.md)
