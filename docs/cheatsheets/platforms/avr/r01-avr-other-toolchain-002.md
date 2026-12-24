---
title: "其他 AVR 工具链命令速查表：avrdude 读取 Flash（ATmega1284P）"
description: "其他 AVR 工具链命令速查表：avrdude 读取 Flash；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 其他 AVR 工具链命令速查表：avrdude 读取 Flash（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **avrdude 读取 Flash**：命令 `avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i`；适用/版本：avrdude 8.0；说明：备份原固件；lock 位保护可能阻止读取。
2. **查看开发板/端口** — 执行 `arduino-cli board list && arduino-cli board listall | grep -i avr`（Arduino CLI 1.x）；操作要点：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动；执行前确认端口/目标/权限与环境变量。
3. **Arduino 库管理**：`arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；版本边界：Arduino CLI 1.x；备注：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口/ISP 权限**：命令 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`；适用/版本：Linux；说明：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口。
5. **Arduino CLI 上传** — 执行 `arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`（Arduino CLI 1.x）；操作要点：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同；执行前确认端口/目标/权限与环境变量。
6. **avrdude bootloader 烧录**：`avrdude -c arduino -p m4809 -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader；失败时先看首个 error/日志，不要反复盲目重试。
7. **读取/写熔丝位**：命令 `avrdude -c usbasp -p m4809 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；适用/版本：avrdude 8.0；说明：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高。
8. **UPDI 下载（megaAVR 0）** — 执行 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`（pymcuprog 3.x）；操作要点：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平；执行前确认端口/目标/权限与环境变量。
9. **Arduino CLI 编译**：`arduino-cli compile --fqbn arduino:avr:uno .`；版本边界：Arduino CLI 1.x / AVR Core 1.8.6；备注：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；失败时先看首个 error/日志，不要反复盲目重试。
10. **编译错误定位**：命令 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称。
11. **安装 AVR 核心** — 执行 `arduino-cli core install arduino:avr && arduino-cli core list`（Arduino CLI 1.x）；操作要点：离线环境需预装核心；第三方板卡需额外 board URL；执行前确认端口/目标/权限与环境变量。
12. **avr-gcc 直接编译**：`avr-gcc -mmcu=m4809 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`；版本边界：avr-gcc 7.3.0；备注：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| avrdude 读取 Flash | avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i | avrdude 8.0 | 备份原固件；lock 位保护可能阻止读取 |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| Arduino 库管理 | arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list | Arduino CLI 1.x | 库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容 |
| 串口/ISP 权限 | ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups \$USER | Linux | 用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口 |
| Arduino CLI 上传 | arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno . | Arduino CLI 1.x | UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同 |
| avrdude bootloader 烧录 | avrdude -c arduino -p m4809 -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | avrdude 8.0 | USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader |

## 命令 / 代码片段

```bash
# 其他 AVR 常用命令片段（按本表顺序执行）
# avrdude 读取 Flash | avrdude 8.0
avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# Arduino 库管理 | Arduino CLI 1.x
arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list
# 串口/ISP 权限 | Linux
ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER
# Arduino CLI 上传 | Arduino CLI 1.x
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .
```

## 使用与核验建议

本页聚焦其他 AVR 的「avrdude 读取 Flash」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega1284P 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：备份原固件；lock 位保护可能阻止读取。
- 边界条件：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「avrdude 读取 Flash」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「avrdude 读取 Flash」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-avr-other-toolchain-009](./r01-avr-other-toolchain-009.md)

---

**上一篇**：[其他 AVR 工具链命令速查表：Arduino 库管理（ATmega16/32](./r01-avr-other-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 工具链命令速查表：生成 HEX/size（ATmega4809 (megaAVR](./r01-avr-other-toolchain-003.md)
