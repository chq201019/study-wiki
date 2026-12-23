---
title: "其他 AVR 工具链命令速查表：查看开发板/端口（ATmega32A）"
description: "其他 AVR 工具链命令速查表：查看开发板/端口；适用 ATmega32A 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega32A / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：查看开发板/端口（ATmega32A）

> **适用型号/版本**：其他 AVR（代表型号：ATmega32A）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32A（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看开发板/端口**：命令 `arduino-cli board list && arduino-cli board listall | grep -i avr`；适用/版本：Arduino CLI 1.x；说明：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
2. **UPDI 下载（megaAVR 0）** — 执行 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`（pymcuprog 3.x）；操作要点：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平；执行前确认端口/目标/权限与环境变量。
3. **avrdude 读取 Flash**：`avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i`；版本边界：avrdude 8.0；备注：备份原固件；lock 位保护可能阻止读取；失败时先看首个 error/日志，不要反复盲目重试。
4. **读取/写熔丝位**：命令 `avrdude -c usbasp -p m4809 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`；适用/版本：avrdude 8.0；说明：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高。
5. **编译错误定位** — 执行 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`（avr-gcc 7.3.0）；操作要点：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称；执行前确认端口/目标/权限与环境变量。
6. **Arduino 库管理**：`arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；版本边界：Arduino CLI 1.x；备注：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容；失败时先看首个 error/日志，不要反复盲目重试。
7. **清理/重编**：命令 `rm -rf build .pio && pio run -e uno`；适用/版本：PlatformIO；说明：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现。
8. **安装 AVR 核心** — 执行 `arduino-cli core install arduino:avr && arduino-cli core list`（Arduino CLI 1.x）；操作要点：离线环境需预装核心；第三方板卡需额外 board URL；执行前确认端口/目标/权限与环境变量。
9. **avrdude USBasp 烧录**：`avrdude -c usbasp -p m4809 -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；失败时先看首个 error/日志，不要反复盲目重试。
10. **Arduino CLI 编译**：命令 `arduino-cli compile --fqbn arduino:avr:uno .`；适用/版本：Arduino CLI 1.x / AVR Core 1.8.6；说明：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定。
11. **PlatformIO 编译烧录** — 执行 `pio run -e uno -t upload && pio device monitor -b 115200`（PlatformIO Core 6.x）；操作要点：platformio.ini 配置 board/framework/upload_port；库依赖；执行前确认端口/目标/权限与环境变量。
12. **烧录 bootloader**：`avrdude -c usbasp -p m328p -U flash:w:optiboot.hex:i -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m`；版本边界：avrdude 8.0；备注：仅作示意：fuse 值必须按目标板/晶振/波特率核对；板卡间不通用；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| UPDI 下载（megaAVR 0） | pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase | pymcuprog 3.x | megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平 |
| avrdude 读取 Flash | avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i | avrdude 8.0 | 备份原固件；lock 位保护可能阻止读取 |
| 读取/写熔丝位 | avrdude -c usbasp -p m4809 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h | avrdude 8.0 | 先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高 |
| 编译错误定位 | avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c | avr-gcc 7.3.0 | region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称 |
| Arduino 库管理 | arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list | Arduino CLI 1.x | 库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容 |

## 命令 / 代码片段

```bash
# 其他 AVR 常用命令片段（按本表顺序执行）
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# UPDI 下载（megaAVR 0） | pymcuprog 3.x
pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase
# avrdude 读取 Flash | avrdude 8.0
avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i
# 读取/写熔丝位 | avrdude 8.0
avrdude -c usbasp -p m4809 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h
# 编译错误定位 | avr-gcc 7.3.0
avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c
```

## 使用与核验建议

在 ATmega32A 上落实「查看开发板/端口」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
- 边界条件：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「查看开发板/端口」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看开发板/端口」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-avr-other-toolchain-006](./r01-avr-other-toolchain-006.md)

---

**上一篇**：[其他 AVR 工具链命令速查表：烧录 bootloader（ATmega4809 (megaAV](./r01-avr-other-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 模块接线速查表：SG90/MG996R 舵机（ATmega16/32 ·](./r01-avr-other-wiring-001.md)
