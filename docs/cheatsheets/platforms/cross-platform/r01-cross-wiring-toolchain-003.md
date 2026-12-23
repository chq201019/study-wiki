---
title: "跨平台模块接线工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线工具链命令速查表：反汇编/尺寸；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台模块接线工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；适用/版本：GNU Arm Embedded 13.x；说明：各平台前缀不同；查 Flash/RAM/崩溃 PC。
2. **云台/OTA 发布** — 执行 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`（各平台 OTA 工具）；操作要点：升级失败恢复；密钥管理；版本兼容；执行前确认端口/目标/权限与环境变量。
3. **Linux SBC 部署**：`scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`；版本边界：OpenSSH 9.x；备注：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用；失败时先看首个 error/日志，不要反复盲目重试。
4. **示波器测量**：命令 `探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`；适用/版本：示波器；说明：探头带宽/衰减；地线环路；高压差分/隔离安全。
5. **通用 GDB/调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver；执行前确认端口/目标/权限与环境变量。
6. **AVR 构建/烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；失败时先看首个 error/日志，不要反复盲目重试。
7. **STM32 构建/烧录**：命令 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；适用/版本：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；说明：SWD/BOOT0/目标供电；RDP 解锁会擦除。
8. **串口监控统一** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致；执行前确认端口/目标/权限与环境变量。
9. **AVR 编译烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份；失败时先看首个 error/日志，不要反复盲目重试。
10. **固件格式/地址**：命令 `.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；适用/版本：各平台工具链；说明：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM。
11. **内存/栈使用分析** — 执行 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`（各工具链）；操作要点：Flash/RAM 余量/栈高水位；大库裁剪；执行前确认端口/目标/权限与环境变量。
12. **网络抓包**：`tcpdump/wireshark；mosquitto_sub/MQTT 调试`；版本边界：Linux/工具；备注：无线路由器抓包；TLS 解密密钥；配网/证书；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm | GNU Arm Embedded 13.x | 各平台前缀不同；查 Flash/RAM/崩溃 PC |
| 云台/OTA 发布 | OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区 | 各平台 OTA 工具 | 升级失败恢复；密钥管理；版本兼容 |
| Linux SBC 部署 | scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app' | OpenSSH 9.x | 架构/libc 匹配；权限/组；systemd 服务；串口 console 备用 |
| 示波器测量 | 探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿 | 示波器 | 探头带宽/衰减；地线环路；高压差分/隔离安全 |
| 通用 GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver |
| AVR 构建/烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置 |

## 命令 / 代码片段

```bash
# 跨平台模块接线 常用命令片段（按本表顺序执行）
# 反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm
# 云台/OTA 发布 | 各平台 OTA 工具
OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区
# Linux SBC 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'
# 示波器测量 | 示波器
探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿
# 通用 GDB/调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'
```

## 使用与核验建议

本页聚焦跨平台模块接线的「反汇编/尺寸」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：各平台前缀不同；查 Flash/RAM/崩溃 PC。
- 边界条件：升级失败恢复；密钥管理；版本兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「反汇编/尺寸」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「反汇编/尺寸」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-wiring-toolchain-005](./r01-cross-wiring-toolchain-005.md)

---

**上一篇**：[跨平台模块接线工具链命令速查表：性能测量（ESP32-S3 / STM32F4 / RP204](./r01-cross-wiring-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / R](./r01-cross-wiring-toolchain-004.md)
