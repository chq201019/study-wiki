---
title: "跨平台错误码对照工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照工具链命令速查表：固件格式/地址；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **固件格式/地址**：命令 `.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；适用/版本：各平台工具链；说明：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM。
2. **万用表检查** — 执行 `通断/电压/电流/二极管档/电阻（断电）`（万用表）；操作要点：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨；执行前确认端口/目标/权限与环境变量。
3. **版本固定/CI**：`# 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag`；版本边界：各平台工具链；备注：避免环境漂移；CI 中实现 build+size+lint+烧录 smoke test；失败时先看首个 error/日志，不要反复盲目重试。
4. **云台/OTA 发布**：命令 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`；适用/版本：各平台 OTA 工具；说明：升级失败恢复；密钥管理；版本兼容。
5. **示波器测量** — 执行 `探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`（示波器）；操作要点：探头带宽/衰减；地线环路；高压差分/隔离安全；执行前确认端口/目标/权限与环境变量。
6. **内存/栈使用分析**：`arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`；版本边界：各工具链；备注：Flash/RAM 余量/栈高水位；大库裁剪；失败时先看首个 error/日志，不要反复盲目重试。
7. **网络抓包**：命令 `tcpdump/wireshark；mosquitto_sub/MQTT 调试`；适用/版本：Linux/工具；说明：无线路由器抓包；TLS 解密密钥；配网/证书。
8. **8051 编译下载** — 执行 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`（SDCC 4.4.0 / stcgal 1.6）；操作要点：冷启动握手；P3.0/P3.1；型号/选项；执行前确认端口/目标/权限与环境变量。
9. **MSP430 编译烧录**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug 0.25；备注：SBW 四线；tilib 驱动；先停 WDT；失败时先看首个 error/日志，不要反复盲目重试。
10. **USB 抓包**：命令 `Wireshark/USBPcap 或硬件 USB 分析仪`；适用/版本：软件/硬件工具；说明：USB 枚举/描述符/CDC 数据；D+/D- 物理层。
11. **AVR 构建/烧录** — 执行 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`（avr-gcc 7.3.0 / avrdude 8.0）；操作要点：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；执行前确认端口/目标/权限与环境变量。
12. **GDB/调试**：`arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 固件格式/地址 | .elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族） | 各平台工具链 | 烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM |
| 万用表检查 | 通断/电压/电流/二极管档/电阻（断电） | 万用表 | 带电测电阻危险；共地/短路检查；5V/3.3V 电源轨 |
| 版本固定/CI | # 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag | 各平台工具链 | 避免环境漂移；CI 中实现 build+size+lint+烧录 smoke test |
| 云台/OTA 发布 | OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区 | 各平台 OTA 工具 | 升级失败恢复；密钥管理；版本兼容 |
| 示波器测量 | 探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿 | 示波器 | 探头带宽/衰减；地线环路；高压差分/隔离安全 |
| 内存/栈使用分析 | arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size | 各工具链 | Flash/RAM 余量/栈高水位；大库裁剪 |

## 命令 / 代码片段

```bash
# 跨平台错误码对照 常用命令片段（按本表顺序执行）
# 固件格式/地址 | 各平台工具链
.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）
# 万用表检查 | 万用表
通断/电压/电流/二极管档/电阻（断电）
# 版本固定/CI | 各平台工具链
# 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag
# 云台/OTA 发布 | 各平台 OTA 工具
OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区
# 示波器测量 | 示波器
探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台错误码对照「固件格式/地址」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM。
- 边界条件：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「固件格式/地址」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「固件格式/地址」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-error-toolchain-001](./r01-cross-error-toolchain-001.md)

---

**上一篇**：[跨平台错误码对照工具链命令速查表：功耗测量（ESP32 / STM32 / RP2040 /](./r01-cross-error-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照工具链命令速查表：反汇编/尺寸（ESP32 / STM32 / RP2040](./r01-cross-error-toolchain-005.md)
