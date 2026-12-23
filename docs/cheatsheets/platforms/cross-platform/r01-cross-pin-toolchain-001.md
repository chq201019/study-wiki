---
title: "跨平台引脚复用与电气工具链命令速查表：RP2040/RP2350 UF2（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气工具链命令速查表：RP2040/RP2350 UF2；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气工具链命令速查表：RP2040/RP2350 UF2（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RP2040/RP2350 UF2**：命令 `cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`；适用/版本：pico-sdk v2.1.x / picotool 2.x；说明：BOOTSEL/UF2 family ID；RP2350 平台/架构。
2. **Linux 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host './app'`（OpenSSH 9.x）；操作要点：架构/libc；systemd；权限/组；执行前确认端口/目标/权限与环境变量。
3. **ESP-IDF 构建/烧录**：`idf.py set-target esp32s3 && idf.py build && idf.py -p PORT flash monitor`；版本边界：ESP-IDF v5.5.x；备注：对应平台 ESP32 系列；target/串口/权限/驱动；失败时先看首个 error/日志，不要反复盲目重试。
4. **ESP32 构建/烧录**：命令 `idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`；适用/版本：ESP-IDF v5.5.x；说明：target/串口/BOOT/权限；USB Serial-JTAG vs UART0。
5. **擦除恢复** — 执行 `esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`（各平台官方工具）；操作要点：提前备份与演练；保留恢复模式；执行前确认端口/目标/权限与环境变量。
6. **烧录前检查**：`读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件`；版本边界：各平台工具；备注：防止烧错板/覆盖校准/安全位；量产记录；失败时先看首个 error/日志，不要反复盲目重试。
7. **nRF west 构建烧录**：命令 `west build -b nrf52840dk/nrf52840 app && west flash`；适用/版本：nRF Connect SDK v3.0.x；说明：board target 格式；nRF53 双核；APPROTECT recover。
8. **云台/OTA 发布** — 执行 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`（各平台 OTA 工具）；操作要点：升级失败恢复；密钥管理；版本兼容；执行前确认端口/目标/权限与环境变量。
9. **网络抓包**：`tcpdump/wireshark；mosquitto_sub/MQTT 调试`；版本边界：Linux/工具；备注：无线路由器抓包；TLS 解密密钥；配网/证书；失败时先看首个 error/日志，不要反复盲目重试。
10. **AVR 构建/烧录**：命令 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置。
11. **GDB/调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同；执行前确认端口/目标/权限与环境变量。
12. **固件格式**：`.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；版本边界：各平台工具链；备注：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| RP2040/RP2350 UF2 | cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2 family ID；RP2350 平台/架构 |
| Linux 部署 | scp app user@host:/home/user/ && ssh user@host './app' | OpenSSH 9.x | 架构/libc；systemd；权限/组 |
| ESP-IDF 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p PORT flash monitor | ESP-IDF v5.5.x | 对应平台 ESP32 系列；target/串口/权限/驱动 |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| 擦除恢复 | esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动 | 各平台官方工具 | 提前备份与演练；保留恢复模式 |
| 烧录前检查 | 读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件 | 各平台工具 | 防止烧错板/覆盖校准/安全位；量产记录 |

## 命令 / 代码片段

```bash
# 跨平台引脚复用与电气 常用命令片段（按本表顺序执行）
# RP2040/RP2350 UF2 | pico-sdk v2.1.x / picotool 2.x
cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u
# Linux 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host './app'
# ESP-IDF 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p PORT flash monitor
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# 擦除恢复 | 各平台官方工具
esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动
```

## 使用与核验建议

本表用于跨平台引脚复用与电气的「RP2040/RP2350 UF2」核对：先确认供电/共地与 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：BOOTSEL/UF2 family ID；RP2350 平台/架构。
- 边界条件：架构/libc；systemd；权限/组。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「RP2040/RP2350 UF2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RP2040/RP2350 UF2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台引脚复用与电气移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS](./r01-cross-pin-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32](./r01-cross-pin-toolchain-002.md)
