---
title: "跨平台错误码对照工具链命令速查表：烧录前检查（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照工具链命令速查表：烧录前检查；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照工具链命令速查表：烧录前检查（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录前检查**：命令 `读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件`；适用/版本：各平台工具；说明：防止烧错板/覆盖校准/安全位；量产记录。
2. **云台/OTA 发布** — 执行 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`（各平台 OTA 工具）；操作要点：升级失败恢复；密钥管理；版本兼容；执行前确认端口/目标/权限与环境变量。
3. **AVR 构建/烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；失败时先看首个 error/日志，不要反复盲目重试。
4. **固件格式**：命令 `.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；适用/版本：各平台工具链；说明：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID。
5. **ESP32 构建/烧录** — 执行 `idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`（ESP-IDF v5.5.x）；操作要点：target/串口/BOOT/权限；USB Serial-JTAG vs UART0；执行前确认端口/目标/权限与环境变量。
6. **固件格式/地址**：`.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；版本边界：各平台工具链；备注：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；失败时先看首个 error/日志，不要反复盲目重试。
7. **通用反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`；适用/版本：GNU Arm Embedded 13.x；说明：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
8. **Linux SBC 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`（OpenSSH 9.x）；操作要点：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用；执行前确认端口/目标/权限与环境变量。
9. **版本控制/发布**：`git tag -a v1.0；生成 release notes；固件版本号写入镜像/查询命令`；版本边界：Git/各工具链；备注：源码/构建工具/配置可追溯到二进制；密钥不入库；失败时先看首个 error/日志，不要反复盲目重试。
10. **CI 构建产物**：命令 `矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`；适用/版本：GitHub Actions/本地脚本；说明：缓存工具链；失败阻断；产物归档可追溯。
11. **RP2040/RP2350 UF2** — 执行 `cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`（pico-sdk v2.1.x / picotool 2.x）；操作要点：BOOTSEL/UF2 family ID；RP2350 平台/架构；执行前确认端口/目标/权限与环境变量。
12. **反汇编/尺寸**：`arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；版本边界：GNU Arm Embedded 13.x；备注：各平台前缀不同；查 Flash/RAM/崩溃 PC；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 烧录前检查 | 读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件 | 各平台工具 | 防止烧错板/覆盖校准/安全位；量产记录 |
| 云台/OTA 发布 | OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区 | 各平台 OTA 工具 | 升级失败恢复；密钥管理；版本兼容 |
| AVR 构建/烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置 |
| 固件格式 | .elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex | 各平台工具链 | 烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| 固件格式/地址 | .elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族） | 各平台工具链 | 烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM |

## 命令 / 代码片段

```bash
# 跨平台错误码对照 常用命令片段（按本表顺序执行）
# 烧录前检查 | 各平台工具
读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件
# 云台/OTA 发布 | 各平台 OTA 工具
OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区
# AVR 构建/烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i
# 固件格式 | 各平台工具链
.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
```

## 使用与核验建议

本表用于跨平台错误码对照的「烧录前检查」核对：先确认供电/共地与 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：防止烧错板/覆盖校准/安全位；量产记录。
- 边界条件：升级失败恢复；密钥管理；版本兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「烧录前检查」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「烧录前检查」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-error-toolchain-005](./r01-cross-error-toolchain-005.md)

---

**上一篇**：[跨平台错误码对照工具链命令速查表：反汇编/尺寸（ESP32 / STM32 / RP2040](./r01-cross-error-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照工具链命令速查表：云台/OTA 发布（ESP32 / STM32 / RP20](./r01-cross-error-toolchain-007.md)
