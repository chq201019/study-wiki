---
title: "跨平台移植指南+验证清单工具链命令速查表：nRF Connect SDK 构建/烧录（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单工具链命令速查表：nRF Connect SDK 构建/烧录；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台移植指南+验证清单工具链命令速查表：nRF Connect SDK 构建/烧录（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nRF Connect SDK 构建/烧录**：命令 `west build -b nrf52840dk/nrf52840 app && west flash`；适用/版本：nRF Connect SDK v3.0.x；说明：Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核。
2. **库管理/离线构建** — 执行 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`（各工具链）；操作要点：版本固定/lockfile；离线镜像/缓存；记录 SDK commit；执行前确认端口/目标/权限与环境变量。
3. **Linux 部署**：`scp app user@host:/home/user/ && ssh user@host './app'`；版本边界：OpenSSH 9.x；备注：架构/libc；systemd；权限/组；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控统一**：命令 `minicom -D /dev/ttyUSB0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致。
5. **Linux SBC 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`（OpenSSH 9.x）；操作要点：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用；执行前确认端口/目标/权限与环境变量。
6. **GDB/调试**：`arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同；失败时先看首个 error/日志，不要反复盲目重试。
7. **示波器测量**：命令 `探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`；适用/版本：示波器；说明：探头带宽/衰减；地线环路；高压差分/隔离安全。
8. **内存/栈使用分析** — 执行 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`（各工具链）；操作要点：Flash/RAM 余量/栈高水位；大库裁剪；执行前确认端口/目标/权限与环境变量。
9. **8051 构建/下载**：`sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；版本边界：SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92；备注：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率；失败时先看首个 error/日志，不要反复盲目重试。
10. **AVR 构建/烧录**：命令 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置。
11. **ESP-IDF 构建/烧录** — 执行 `idf.py set-target esp32s3 && idf.py build && idf.py -p PORT flash monitor`（ESP-IDF v5.5.x）；操作要点：对应平台 ESP32 系列；target/串口/权限/驱动；执行前确认端口/目标/权限与环境变量。
12. **逻辑分析仪抓包**：`Saleae/DSLogic/低成本 24MHz 分析仪；PulseView/协议解码 I2C/SPI/UART`；版本边界：硬件/软件工具；备注：共地；通道数/采样率足够；解码设置匹配（地址/速率/位序）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| nRF Connect SDK 构建/烧录 | west build -b nrf52840dk/nrf52840 app && west flash | nRF Connect SDK v3.0.x | Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核 |
| 库管理/离线构建 | arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定 | 各工具链 | 版本固定/lockfile；离线镜像/缓存；记录 SDK commit |
| Linux 部署 | scp app user@host:/home/user/ && ssh user@host './app' | OpenSSH 9.x | 架构/libc；systemd；权限/组 |
| 串口监控统一 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | 3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致 |
| Linux SBC 部署 | scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app' | OpenSSH 9.x | 架构/libc 匹配；权限/组；systemd 服务；串口 console 备用 |
| GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同 |

## 命令 / 代码片段

```bash
# 跨平台移植指南+验证清单 常用命令片段（按本表顺序执行）
# nRF Connect SDK 构建/烧录 | nRF Connect SDK v3.0.x
west build -b nrf52840dk/nrf52840 app && west flash
# 库管理/离线构建 | 各工具链
arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定
# Linux 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host './app'
# 串口监控统一 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# Linux SBC 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'
```

## 使用与核验建议

在 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号上落实「nRF Connect SDK 构建/烧录」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核。
- 边界条件：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「nRF Connect SDK 构建/烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nRF Connect SDK 构建/烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-porting-toolchain-004](./r01-cross-porting-toolchain-004.md)

---

**上一篇**：[跨平台移植指南+验证清单工具链命令速查表：云台/OTA 发布（ESP32 ↔ STM32 /](./r01-cross-porting-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单模块接线速查表：WS2812B（跨平台）（ESP32 ↔ STM32](./r01-cross-porting-wiring-001.md)
