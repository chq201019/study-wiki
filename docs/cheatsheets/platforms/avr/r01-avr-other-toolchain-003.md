---
title: "其他 AVR 工具链命令速查表：生成 HEX/size（ATmega4809 (megaAVR 0-series)）"
description: "其他 AVR 工具链命令速查表：生成 HEX/size；适用 ATmega4809 (megaAVR 0-series) 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega4809 (megaAVR 0-series) / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：生成 HEX/size（ATmega4809 (megaAVR 0-series)）

> **适用型号/版本**：其他 AVR（代表型号：ATmega4809 (megaAVR 0-series)）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega4809 (megaAVR 0-series)（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **生成 HEX/size**：命令 `avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf`；适用/版本：avr-gcc 7.3.0 / avr-size 2.40；说明：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss。
2. **PlatformIO 编译烧录** — 执行 `pio run -e uno -t upload && pio device monitor -b 115200`（PlatformIO Core 6.x）；操作要点：platformio.ini 配置 board/framework/upload_port；库依赖；执行前确认端口/目标/权限与环境变量。
3. **UPDI 下载（megaAVR 0）**：`pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`；版本边界：pymcuprog 3.x；备注：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平；失败时先看首个 error/日志，不要反复盲目重试。
4. **Arduino 库管理**：命令 `arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list`；适用/版本：Arduino CLI 1.x；说明：库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容。
5. **Arduino CLI 编译** — 执行 `arduino-cli compile --fqbn arduino:avr:uno .`（Arduino CLI 1.x / AVR Core 1.8.6）；操作要点：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；执行前确认端口/目标/权限与环境变量。
6. **avrdude bootloader 烧录**：`avrdude -c arduino -p m4809 -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader；失败时先看首个 error/日志，不要反复盲目重试。
7. **编译错误定位**：命令 `avr-gcc -mmcu=m328p -DF_CPU=16000000UL -Os -Wall -Wextra -Wl,-Map=app.map -o app.elf app.c`；适用/版本：avr-gcc 7.3.0；说明：region overflow 查 .map；未定义引用查库链接；中断向量/ISR 名称。
8. **avrdude USBasp 烧录** — 执行 `avrdude -c usbasp -p m4809 -U flash:w:app.hex:i`（avrdude 8.0）；操作要点：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；执行前确认端口/目标/权限与环境变量。
9. **avrdude 读取 Flash**：`avrdude -c usbasp -p m4809 -U flash:r:backup.hex:i`；版本边界：avrdude 8.0；备注：备份原固件；lock 位保护可能阻止读取；失败时先看首个 error/日志，不要反复盲目重试。
10. **Arduino CLI 上传**：命令 `arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；适用/版本：Arduino CLI 1.x；说明：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同。
11. **读取/写熔丝位** — 执行 `avrdude -c usbasp -p m4809 -U hfuse:r:-:h -U lfuse:r:-:h -U efuse:r:-:h`（avrdude 8.0）；操作要点：先读后写并备份；CKDIV8/BOOTSZ/BODLEVEL/RSTDISBL/DWEN 风险高；执行前确认端口/目标/权限与环境变量。
12. **清理/重编**：`rm -rf build .pio && pio run -e uno`；版本边界：PlatformIO；备注：缓存问题导致奇怪错误时可清理重建；保留 lock 文件可复现；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 生成 HEX/size | avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf | avr-gcc 7.3.0 / avr-size 2.40 | Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss |
| PlatformIO 编译烧录 | pio run -e uno -t upload && pio device monitor -b 115200 | PlatformIO Core 6.x | platformio.ini 配置 board/framework/upload_port；库依赖 |
| UPDI 下载（megaAVR 0） | pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase | pymcuprog 3.x | megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平 |
| Arduino 库管理 | arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list | Arduino CLI 1.x | 库版本锁定；AVR 资源有限，避免大库；检查库与核心兼容 |
| Arduino CLI 编译 | arduino-cli compile --fqbn arduino:avr:uno . | Arduino CLI 1.x / AVR Core 1.8.6 | FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定 |
| avrdude bootloader 烧录 | avrdude -c arduino -p m4809 -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | avrdude 8.0 | USB-TTL 接 D0/D1 交叉 + GND；DTR 复位电容；波特率匹配 bootloader |

## 命令 / 代码片段

```bash
# 其他 AVR 常用命令片段（按本表顺序执行）
# 生成 HEX/size | avr-gcc 7.3.0 / avr-size 2.40
avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=m4809 --format=avr app.elf
# PlatformIO 编译烧录 | PlatformIO Core 6.x
pio run -e uno -t upload && pio device monitor -b 115200
# UPDI 下载（megaAVR 0） | pymcuprog 3.x
pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase
# Arduino 库管理 | Arduino CLI 1.x
arduino-cli lib install "Adafruit GFX Library" && arduino-cli lib list
# Arduino CLI 编译 | Arduino CLI 1.x / AVR Core 1.8.6
arduino-cli compile --fqbn arduino:avr:uno .
```

## 使用与核验建议

用于其他 AVR 项目评审时，可按「生成 HEX/size」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega4809 (megaAVR 0-series) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss。
- 边界条件：platformio.ini 配置 board/framework/upload_port；库依赖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「生成 HEX/size」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「生成 HEX/size」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[其他 AVR 工具链命令速查表：avrdude 读取 Flash（ATmega1284P · R](./r01-avr-other-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 工具链命令速查表：Arduino CLI 编译（ATmega32A](./r01-avr-other-toolchain-004.md)
