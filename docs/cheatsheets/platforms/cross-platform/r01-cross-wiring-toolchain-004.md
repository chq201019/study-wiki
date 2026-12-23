---
title: "跨平台模块接线工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线工具链命令速查表：库管理/离线构建；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台模块接线 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 / 各平台 SDK I2C/SPI/UART/ADC API"
sources:
  - "模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）"
  - "各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）"
  - "SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图"
  - "跨平台模块接线 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台模块接线工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **库管理/离线构建**：命令 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`；适用/版本：各工具链；说明：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
2. **版本控制/发布** — 执行 `git tag -a v1.0；生成 release notes；固件版本号写入镜像/查询命令`（Git/各工具链）；操作要点：源码/构建工具/配置可追溯到二进制；密钥不入库；执行前确认端口/目标/权限与环境变量。
3. **STM32 构建/烧录**：`cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；版本边界：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；备注：SWD/BOOT0/目标供电；RDP 解锁会擦除；失败时先看首个 error/日志，不要反复盲目重试。
4. **调试接口**：命令 `ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART`；适用/版本：各平台文档；说明：共地/电平/驱动/权限；调试锁定风险。
5. **RP2040/RP2350 UF2** — 执行 `cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`（pico-sdk v2.1.x / picotool 2.x）；操作要点：BOOTSEL/UF2 family ID；RP2350 平台/架构；执行前确认端口/目标/权限与环境变量。
6. **固件格式**：`.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；版本边界：各平台工具链；备注：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB/调试**：命令 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同。
8. **万用表检查** — 执行 `通断/电压/电流/二极管档/电阻（断电）`（万用表）；操作要点：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨；执行前确认端口/目标/权限与环境变量。
9. **STM32 构建/烧录**：`cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；版本边界：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；备注：SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本；失败时先看首个 error/日志，不要反复盲目重试。
10. **CAN/RS485 调试**：命令 `candump/cansend；RS485 USB 转换器；逻辑分析仪`；适用/版本：can-utils/硬件；说明：120Ω 终端；波特率；DE 切换；双绞线。
11. **固件格式/地址** — 执行 `.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`（各平台工具链）；操作要点：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；执行前确认端口/目标/权限与环境变量。
12. **nRF west 构建烧录**：`west build -b nrf52840dk/nrf52840 app && west flash`；版本边界：nRF Connect SDK v3.0.x；备注：board target 格式；nRF53 双核；APPROTECT recover；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 库管理/离线构建 | arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定 | 各工具链 | 版本固定/lockfile；离线镜像/缓存；记录 SDK commit |
| 版本控制/发布 | git tag -a v1.0；生成 release notes；固件版本号写入镜像/查询命令 | Git/各工具链 | 源码/构建工具/配置可追溯到二进制；密钥不入库 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |
| 调试接口 | ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART | 各平台文档 | 共地/电平/驱动/权限；调试锁定风险 |
| RP2040/RP2350 UF2 | cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2 family ID；RP2350 平台/架构 |
| 固件格式 | .elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex | 各平台工具链 | 烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID |

## 命令 / 代码片段

```bash
# 跨平台模块接线 常用命令片段（按本表顺序执行）
# 库管理/离线构建 | 各工具链
arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定
# 版本控制/发布 | Git/各工具链
git tag -a v1.0；生成 release notes；固件版本号写入镜像/查询命令
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
# 调试接口 | 各平台文档
ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART
# RP2040/RP2350 UF2 | pico-sdk v2.1.x / picotool 2.x
cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u
```

## 使用与核验建议

用于跨平台模块接线项目评审时，可按「库管理/离线构建」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
- 边界条件：源码/构建工具/配置可追溯到二进制；密钥不入库。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「库管理/离线构建」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「库管理/离线构建」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）
- SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图
- 跨平台模块接线官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-wiring-toolchain-002](./r01-cross-wiring-toolchain-002.md)

---

**上一篇**：[跨平台模块接线工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32F4 / RP2](./r01-cross-wiring-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线工具链命令速查表：nRF Connect SDK 构建/烧录（ESP32-S3](./r01-cross-wiring-toolchain-005.md)
