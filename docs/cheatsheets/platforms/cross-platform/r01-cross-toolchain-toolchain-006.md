---
title: "跨平台工具链命令工具链命令速查表：调试接口对比（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令工具链命令速查表：调试接口对比；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台工具链命令工具链命令速查表：调试接口对比（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **调试接口对比**：命令 `ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART`；适用/版本：各平台文档；说明：接线/电平/驱动/权限/目标供电；先共地再接信号。
2. **通用反汇编/尺寸** — 执行 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`（GNU Arm Embedded 13.x）；操作要点：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址；执行前确认端口/目标/权限与环境变量。
3. **AVR 构建/烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；失败时先看首个 error/日志，不要反复盲目重试。
4. **8051 构建/下载**：命令 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；适用/版本：SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92；说明：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率。
5. **nRF Connect SDK 构建/烧录** — 执行 `west build -b nrf52840dk/nrf52840 app && west flash`（nRF Connect SDK v3.0.x）；操作要点：Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核；执行前确认端口/目标/权限与环境变量。
6. **RP2040/RP2350 UF2**：`cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：pico-sdk v2.1.x / picotool 2.x；备注：BOOTSEL/UF2 family ID；RP2350 平台/架构；失败时先看首个 error/日志，不要反复盲目重试。
7. **功耗测量**：命令 `PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`；适用/版本：仪器；说明：断开调试器/LED；不同模式平均/峰值电流。
8. **8051 编译下载** — 执行 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`（SDCC 4.4.0 / stcgal 1.6）；操作要点：冷启动握手；P3.0/P3.1；型号/选项；执行前确认端口/目标/权限与环境变量。
9. **CI 构建产物**：`矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`；版本边界：GitHub Actions/本地脚本；备注：缓存工具链；失败阻断；产物归档可追溯；失败时先看首个 error/日志，不要反复盲目重试。
10. **云台/OTA 发布**：命令 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`；适用/版本：各平台 OTA 工具；说明：升级失败恢复；密钥管理；版本兼容。
11. **库管理/离线构建** — 执行 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`（各工具链）；操作要点：版本固定/lockfile；离线镜像/缓存；记录 SDK commit；执行前确认端口/目标/权限与环境变量。
12. **MSP430 编译烧录**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug 0.25；备注：SBW 四线；tilib 驱动；先停 WDT；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 调试接口对比 | ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART | 各平台文档 | 接线/电平/驱动/权限/目标供电；先共地再接信号 |
| 通用反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf \| head -80 | GNU Arm Embedded 13.x | 各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址 |
| AVR 构建/烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置 |
| 8051 构建/下载 | sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex | SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92 | 冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率 |
| nRF Connect SDK 构建/烧录 | west build -b nrf52840dk/nrf52840 app && west flash | nRF Connect SDK v3.0.x | Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核 |
| RP2040/RP2350 UF2 | cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2 family ID；RP2350 平台/架构 |

## 命令 / 代码片段

```bash
# 跨平台工具链命令 常用命令片段（按本表顺序执行）
# 调试接口对比 | 各平台文档
ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART
# 通用反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80
# AVR 构建/烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i
# 8051 构建/下载 | SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92
sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex
# nRF Connect SDK 构建/烧录 | nRF Connect SDK v3.0.x
west build -b nrf52840dk/nrf52840 app && west flash
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台工具链命令的「调试接口对比」往往牵涉时钟、复用与电平三处约束，ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：接线/电平/驱动/权限/目标供电；先共地再接信号。
- 边界条件：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「调试接口对比」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「调试接口对比」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-toolchain-toolchain-004](./r01-cross-toolchain-toolchain-004.md)

---

**上一篇**：[跨平台工具链命令工具链命令速查表：8051 编译下载（ESP-IDF / STM32CubeI](./r01-cross-toolchain-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令模块接线速查表：BTS7960/DRV8871 直流电机驱动（跨平台）（ESP](./r01-cross-toolchain-wiring-001.md)
