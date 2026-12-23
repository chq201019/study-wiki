---
title: "跨平台工具链命令工具链命令速查表：日志系统（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令工具链命令速查表：日志系统；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令工具链命令速查表：日志系统（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **日志系统**：命令 `ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl`；适用/版本：各平台；说明：日志级别/缓冲/中断安全；生产裁剪/脱敏。
2. **串口监控** — 执行 `picocom -b 115200 /dev/ttyUSB0`（picocom 3.1 / minicom 2.9）；操作要点：TX/RX 交叉+GND；3.3V TTL；console 占用；执行前确认端口/目标/权限与环境变量。
3. **STM32 构建/烧录**：`cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；版本边界：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；备注：SWD/BOOT0/目标供电；RDP 解锁会擦除；失败时先看首个 error/日志，不要反复盲目重试。
4. **示波器测量**：命令 `探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`；适用/版本：示波器；说明：探头带宽/衰减；地线环路；高压差分/隔离安全。
5. **网络抓包** — 执行 `tcpdump/wireshark；mosquitto_sub/MQTT 调试`（Linux/工具）；操作要点：无线路由器抓包；TLS 解密密钥；配网/证书；执行前确认端口/目标/权限与环境变量。
6. **串口监控统一**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致；失败时先看首个 error/日志，不要反复盲目重试。
7. **反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；适用/版本：GNU Arm Embedded 13.x；说明：各平台前缀不同；查 Flash/RAM/崩溃 PC。
8. **MSP430 构建/烧录** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`（MSP430-GCC 9.3.1.11 / mspdebug 0.25）；操作要点：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动；执行前确认端口/目标/权限与环境变量。
9. **CI 构建产物**：`矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`；版本边界：GitHub Actions/本地脚本；备注：缓存工具链；失败阻断；产物归档可追溯；失败时先看首个 error/日志，不要反复盲目重试。
10. **AVR 编译烧录**：命令 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份。
11. **万用表检查** — 执行 `通断/电压/电流/二极管档/电阻（断电）`（万用表）；操作要点：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨；执行前确认端口/目标/权限与环境变量。
12. **RP2040/RP2350 UF2**：`cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：pico-sdk v2.1.x / picotool 2.x；备注：BOOTSEL/UF2 family ID；RP2350 平台/架构；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 日志系统 | ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl | 各平台 | 日志级别/缓冲/中断安全；生产裁剪/脱敏 |
| 串口监控 | picocom -b 115200 /dev/ttyUSB0 | picocom 3.1 / minicom 2.9 | TX/RX 交叉+GND；3.3V TTL；console 占用 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |
| 示波器测量 | 探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿 | 示波器 | 探头带宽/衰减；地线环路；高压差分/隔离安全 |
| 网络抓包 | tcpdump/wireshark；mosquitto_sub/MQTT 调试 | Linux/工具 | 无线路由器抓包；TLS 解密密钥；配网/证书 |
| 串口监控统一 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | 3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致 |

## 命令 / 代码片段

```bash
# 跨平台工具链命令 常用命令片段（按本表顺序执行）
# 日志系统 | 各平台
ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl
# 串口监控 | picocom 3.1 / minicom 2.9
picocom -b 115200 /dev/ttyUSB0
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
# 示波器测量 | 示波器
探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿
# 网络抓包 | Linux/工具
tcpdump/wireshark；mosquitto_sub/MQTT 调试
```

## 使用与核验建议

在 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 上落实「日志系统」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：日志级别/缓冲/中断安全；生产裁剪/脱敏。
- 边界条件：TX/RX 交叉+GND；3.3V TTL；console 占用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「日志系统」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「日志系统」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-toolchain-toolchain-005](./r01-cross-toolchain-toolchain-005.md)

---

**上一篇**：[跨平台工具链命令移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒（ES](./r01-cross-toolchain-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令工具链命令速查表：通用 GDB/调试（ESP-IDF / STM32CubeI](./r01-cross-toolchain-toolchain-002.md)
