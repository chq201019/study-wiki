---
title: "跨平台错误码对照工具链命令速查表：功耗测量（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照工具链命令速查表：功耗测量；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台错误码对照 / ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC / 各平台官方工具链与 SDK 文档 2026-12 核验版"
sources:
  - "各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）"
  - "ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ"
  - "nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors"
  - "跨平台错误码对照 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台错误码对照工具链命令速查表：功耗测量（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **功耗测量**：命令 `PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`；适用/版本：仪器；说明：断开调试器/LED；不同模式平均/峰值电流。
2. **AVR 构建/烧录** — 执行 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`（avr-gcc 7.3.0 / avrdude 8.0）；操作要点：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；执行前确认端口/目标/权限与环境变量。
3. **擦除恢复**：`esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`；版本边界：各平台官方工具；备注：提前备份与演练；保留恢复模式；失败时先看首个 error/日志，不要反复盲目重试。
4. **固件格式**：命令 `.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；适用/版本：各平台工具链；说明：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID。
5. **Linux 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host './app'`（OpenSSH 9.x）；操作要点：架构/libc；systemd；权限/组；执行前确认端口/目标/权限与环境变量。
6. **STM32 构建/烧录**：`cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；版本边界：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；备注：SWD/BOOT0/目标供电；RDP 解锁会擦除；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB/调试**：命令 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同。
8. **nRF west 构建烧录** — 执行 `west build -b nrf52840dk/nrf52840 app && west flash`（nRF Connect SDK v3.0.x）；操作要点：board target 格式；nRF53 双核；APPROTECT recover；执行前确认端口/目标/权限与环境变量。
9. **烧录前检查**：`读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件`；版本边界：各平台工具；备注：防止烧错板/覆盖校准/安全位；量产记录；失败时先看首个 error/日志，不要反复盲目重试。
10. **内存/栈使用分析**：命令 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`；适用/版本：各工具链；说明：Flash/RAM 余量/栈高水位；大库裁剪。
11. **网络抓包** — 执行 `tcpdump/wireshark；mosquitto_sub/MQTT 调试`（Linux/工具）；操作要点：无线路由器抓包；TLS 解密密钥；配网/证书；执行前确认端口/目标/权限与环境变量。
12. **反汇编/尺寸**：`arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；版本边界：GNU Arm Embedded 13.x；备注：各平台前缀不同；查 Flash/RAM/崩溃 PC；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 功耗测量 | PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针 | 仪器 | 断开调试器/LED；不同模式平均/峰值电流 |
| AVR 构建/烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置 |
| 擦除恢复 | esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动 | 各平台官方工具 | 提前备份与演练；保留恢复模式 |
| 固件格式 | .elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex | 各平台工具链 | 烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID |
| Linux 部署 | scp app user@host:/home/user/ && ssh user@host './app' | OpenSSH 9.x | 架构/libc；systemd；权限/组 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |

## 命令 / 代码片段

```bash
# 跨平台错误码对照 常用命令片段（按本表顺序执行）
# 功耗测量 | 仪器
PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针
# AVR 构建/烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i
# 擦除恢复 | 各平台官方工具
esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动
# 固件格式 | 各平台工具链
.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex
# Linux 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host './app'
```

## 使用与核验建议

排查跨平台错误码对照的「功耗测量」问题时，先对照本表确认 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：断开调试器/LED；不同模式平均/峰值电流。
- 边界条件：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「功耗测量」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「功耗测量」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ
- nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors
- 跨平台错误码对照官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-error-toolchain-006](./r01-cross-error-toolchain-006.md)

---

**上一篇**：[跨平台错误码对照工具链命令速查表：调试接口（ESP32 / STM32 / RP2040 /](./r01-cross-error-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040](./r01-cross-error-toolchain-004.md)
