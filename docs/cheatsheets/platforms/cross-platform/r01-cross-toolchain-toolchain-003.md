---
title: "跨平台工具链命令工具链命令速查表：通用反汇编/尺寸（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令工具链命令速查表：通用反汇编/尺寸；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令工具链命令速查表：通用反汇编/尺寸（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **通用反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`；适用/版本：GNU Arm Embedded 13.x；说明：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
2. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD/BOOT0/目标供电；RDP 解锁会擦除；执行前确认端口/目标/权限与环境变量。
3. **Linux 部署**：`scp app user@host:/home/user/ && ssh user@host './app'`；版本边界：OpenSSH 9.x；备注：架构/libc；systemd；权限/组；失败时先看首个 error/日志，不要反复盲目重试。
4. **擦除/恢复**：命令 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；适用/版本：各平台官方工具；说明：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖。
5. **AVR 构建/烧录** — 执行 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`（avr-gcc 7.3.0 / avrdude 8.0）；操作要点：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；执行前确认端口/目标/权限与环境变量。
6. **nRF west 构建烧录**：`west build -b nrf52840dk/nrf52840 app && west flash`；版本边界：nRF Connect SDK v3.0.x；备注：board target 格式；nRF53 双核；APPROTECT recover；失败时先看首个 error/日志，不要反复盲目重试。
7. **通用 GDB/调试**：命令 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver。
8. **云台/OTA 发布** — 执行 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`（各平台 OTA 工具）；操作要点：升级失败恢复；密钥管理；版本兼容；执行前确认端口/目标/权限与环境变量。
9. **固件格式**：`.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；版本边界：各平台工具链；备注：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID；失败时先看首个 error/日志，不要反复盲目重试。
10. **版本控制/发布**：命令 `git tag -a v1.0；生成 release notes；固件版本号写入镜像/查询命令`；适用/版本：Git/各工具链；说明：源码/构建工具/配置可追溯到二进制；密钥不入库。
11. **烧录前检查** — 执行 `读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件`（各平台工具）；操作要点：防止烧错板/覆盖校准/安全位；量产记录；执行前确认端口/目标/权限与环境变量。
12. **RP2040/RP2350 构建/烧录**：`cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2`；版本边界：pico-sdk v2.1.x / picotool 2.x；备注：BOOTSEL/UF2；RP2350 平台/架构选择；family ID；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 通用反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf \| head -80 | GNU Arm Embedded 13.x | 各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |
| Linux 部署 | scp app user@host:/home/user/ && ssh user@host './app' | OpenSSH 9.x | 架构/libc；systemd；权限/组 |
| 擦除/恢复 | esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动 | 各平台官方工具 | 保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖 |
| AVR 构建/烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置 |
| nRF west 构建烧录 | west build -b nrf52840dk/nrf52840 app && west flash | nRF Connect SDK v3.0.x | board target 格式；nRF53 双核；APPROTECT recover |

## 命令 / 代码片段

```bash
# 跨平台工具链命令 常用命令片段（按本表顺序执行）
# 通用反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
# Linux 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host './app'
# 擦除/恢复 | 各平台官方工具
esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动
# AVR 构建/烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i
```

## 使用与核验建议

用于跨平台工具链命令项目评审时，可按「通用反汇编/尺寸」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
- 边界条件：SWD/BOOT0/目标供电；RDP 解锁会擦除。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「通用反汇编/尺寸」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「通用反汇编/尺寸」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台工具链命令工具链命令速查表：通用 GDB/调试（ESP-IDF / STM32CubeI](./r01-cross-toolchain-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令工具链命令速查表：RP2040/RP2350 UF2（ESP-IDF / ST](./r01-cross-toolchain-toolchain-004.md)
