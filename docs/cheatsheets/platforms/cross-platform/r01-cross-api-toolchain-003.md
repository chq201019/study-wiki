---
title: "跨平台 API 对照工具链命令速查表：CI 构建产物（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照工具链命令速查表：CI 构建产物；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台 API 对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 / 各平台官方 SDK 2026-12 核验版本"
sources:
  - "各平台官方 SDK 与 API 参考文档（2026-12 核验版）"
  - "Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x"
  - "Linux libgpiod v2.x / MicroPython v1.24+ 文档"
  - "跨平台 API 对照 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台 API 对照工具链命令速查表：CI 构建产物（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CI 构建产物**：命令 `矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`；适用/版本：GitHub Actions/本地脚本；说明：缓存工具链；失败阻断；产物归档可追溯。
2. **AVR 编译烧录** — 执行 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`（avr-gcc 7.3.0 / avrdude 8.0）；操作要点：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份；执行前确认端口/目标/权限与环境变量。
3. **MSP430 构建/烧录**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug 0.25；备注：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动；失败时先看首个 error/日志，不要反复盲目重试。
4. **擦除/恢复**：命令 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；适用/版本：各平台官方工具；说明：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖。
5. **示波器测量** — 执行 `探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`（示波器）；操作要点：探头带宽/衰减；地线环路；高压差分/隔离安全；执行前确认端口/目标/权限与环境变量。
6. **8051 构建/下载**：`sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；版本边界：SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92；备注：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率；失败时先看首个 error/日志，不要反复盲目重试。
7. **版本控制/发布**：命令 `git tag -a v1.0；生成 release notes；固件版本号写入镜像/查询命令`；适用/版本：Git/各工具链；说明：源码/构建工具/配置可追溯到二进制；密钥不入库。
8. **RP2040/RP2350 UF2** — 执行 `cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`（pico-sdk v2.1.x / picotool 2.x）；操作要点：BOOTSEL/UF2 family ID；RP2350 平台/架构；执行前确认端口/目标/权限与环境变量。
9. **日志系统**：`ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl`；版本边界：各平台；备注：日志级别/缓冲/中断安全；生产裁剪/脱敏；失败时先看首个 error/日志，不要反复盲目重试。
10. **版本固定/CI**：命令 `# 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag`；适用/版本：各平台工具链；说明：避免环境漂移；CI 中实现 build+size+lint+烧录 smoke test。
11. **Linux SBC 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`（OpenSSH 9.x）；操作要点：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用；执行前确认端口/目标/权限与环境变量。
12. **反汇编/尺寸**：`arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；版本边界：GNU Arm Embedded 13.x；备注：各平台前缀不同；查 Flash/RAM/崩溃 PC；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| CI 构建产物 | 矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名 | GitHub Actions/本地脚本 | 缓存工具链；失败阻断；产物归档可追溯 |
| AVR 编译烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份 |
| MSP430 构建/烧录 | msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex" | MSP430-GCC 9.3.1.11 / mspdebug 0.25 | SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动 |
| 擦除/恢复 | esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动 | 各平台官方工具 | 保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖 |
| 示波器测量 | 探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿 | 示波器 | 探头带宽/衰减；地线环路；高压差分/隔离安全 |
| 8051 构建/下载 | sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex | SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92 | 冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率 |

## 命令 / 代码片段

```bash
# 跨平台 API 对照 常用命令片段（按本表顺序执行）
# CI 构建产物 | GitHub Actions/本地脚本
矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名
# AVR 编译烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
# MSP430 构建/烧录 | MSP430-GCC 9.3.1.11 / mspdebug 0.25
msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"
# 擦除/恢复 | 各平台官方工具
esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动
# 示波器测量 | 示波器
探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿
```

## 使用与核验建议

排查跨平台 API 对照的「CI 构建产物」问题时，先对照本表确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：缓存工具链；失败阻断；产物归档可追溯。
- 边界条件：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「CI 构建产物」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CI 构建产物」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x
- Linux libgpiod v2.x / MicroPython v1.24+ 文档
- 跨平台 API 对照官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-api-toolchain-004](./r01-cross-api-toolchain-004.md)

---

**上一篇**：[跨平台 API 对照工具链命令速查表：8051 编译下载（ESP32-S3 / STM32F4](./r01-cross-api-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照工具链命令速查表：Linux 部署（ESP32-S3 / STM32F4](./r01-cross-api-toolchain-004.md)
