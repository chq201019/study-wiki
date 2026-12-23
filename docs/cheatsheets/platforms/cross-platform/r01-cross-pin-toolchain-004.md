---
title: "跨平台引脚复用与电气工具链命令速查表：MSP430 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气工具链命令速查表：MSP430 构建/烧录；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台引脚复用与电气工具链命令速查表：MSP430 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MSP430 构建/烧录**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug 0.25；说明：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动。
2. **逻辑分析仪抓包** — 执行 `Saleae/DSLogic/低成本 24MHz 分析仪；PulseView/协议解码 I2C/SPI/UART`（硬件/软件工具）；操作要点：共地；通道数/采样率足够；解码设置匹配（地址/速率/位序）；执行前确认端口/目标/权限与环境变量。
3. **擦除恢复**：`esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`；版本边界：各平台官方工具；备注：提前备份与演练；保留恢复模式；失败时先看首个 error/日志，不要反复盲目重试。
4. **ESP32 构建/烧录**：命令 `idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`；适用/版本：ESP-IDF v5.5.x；说明：target/串口/BOOT/权限；USB Serial-JTAG vs UART0。
5. **Linux SBC 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`（OpenSSH 9.x）；操作要点：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用；执行前确认端口/目标/权限与环境变量。
6. **GDB/调试**：`arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同；失败时先看首个 error/日志，不要反复盲目重试。
7. **擦除/恢复**：命令 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；适用/版本：各平台官方工具；说明：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖。
8. **网络抓包** — 执行 `tcpdump/wireshark；mosquitto_sub/MQTT 调试`（Linux/工具）；操作要点：无线路由器抓包；TLS 解密密钥；配网/证书；执行前确认端口/目标/权限与环境变量。
9. **内存/栈使用分析**：`arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`；版本边界：各工具链；备注：Flash/RAM 余量/栈高水位；大库裁剪；失败时先看首个 error/日志，不要反复盲目重试。
10. **nRF west 构建烧录**：命令 `west build -b nrf52840dk/nrf52840 app && west flash`；适用/版本：nRF Connect SDK v3.0.x；说明：board target 格式；nRF53 双核；APPROTECT recover。
11. **MSP430 编译烧录** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`（MSP430-GCC 9.3.1.11 / mspdebug 0.25）；操作要点：SBW 四线；tilib 驱动；先停 WDT；执行前确认端口/目标/权限与环境变量。
12. **调试接口对比**：`ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART`；版本边界：各平台文档；备注：接线/电平/驱动/权限/目标供电；先共地再接信号；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| MSP430 构建/烧录 | msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex" | MSP430-GCC 9.3.1.11 / mspdebug 0.25 | SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动 |
| 逻辑分析仪抓包 | Saleae/DSLogic/低成本 24MHz 分析仪；PulseView/协议解码 I2C/SPI/UART | 硬件/软件工具 | 共地；通道数/采样率足够；解码设置匹配（地址/速率/位序） |
| 擦除恢复 | esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动 | 各平台官方工具 | 提前备份与演练；保留恢复模式 |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| Linux SBC 部署 | scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app' | OpenSSH 9.x | 架构/libc 匹配；权限/组；systemd 服务；串口 console 备用 |
| GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同 |

## 命令 / 代码片段

```bash
# 跨平台引脚复用与电气 常用命令片段（按本表顺序执行）
# MSP430 构建/烧录 | MSP430-GCC 9.3.1.11 / mspdebug 0.25
msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"
# 逻辑分析仪抓包 | 硬件/软件工具
Saleae/DSLogic/低成本 24MHz 分析仪；PulseView/协议解码 I2C/SPI/UART
# 擦除恢复 | 各平台官方工具
esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# Linux SBC 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'
```

## 使用与核验建议

本页聚焦跨平台引脚复用与电气的「MSP430 构建/烧录」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动。
- 边界条件：共地；通道数/采样率足够；解码设置匹配（地址/速率/位序）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「MSP430 构建/烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MSP430 构建/烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-pin-toolchain-002](./r01-cross-pin-toolchain-002.md)

---

**上一篇**：[跨平台引脚复用与电气工具链命令速查表：通用反汇编/尺寸（ESP32-S3 / STM32 /](./r01-cross-pin-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32 / RP](./r01-cross-pin-toolchain-005.md)
