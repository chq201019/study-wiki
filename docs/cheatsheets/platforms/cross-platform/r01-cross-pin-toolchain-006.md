---
title: "跨平台引脚复用与电气工具链命令速查表：ESP32 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气工具链命令速查表：ESP32 构建/烧录；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气工具链命令速查表：ESP32 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ESP32 构建/烧录**：命令 `idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`；适用/版本：ESP-IDF v5.5.x；说明：target/串口/BOOT/权限；USB Serial-JTAG vs UART0。
2. **擦除/恢复** — 执行 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`（各平台官方工具）；操作要点：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；执行前确认端口/目标/权限与环境变量。
3. **STM32 构建/烧录**：`cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；版本边界：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；备注：SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本；失败时先看首个 error/日志，不要反复盲目重试。
4. **功耗测量**：命令 `PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`；适用/版本：仪器；说明：断开调试器/LED；不同模式平均/峰值电流。
5. **云台/OTA 发布** — 执行 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`（各平台 OTA 工具）；操作要点：升级失败恢复；密钥管理；版本兼容；执行前确认端口/目标/权限与环境变量。
6. **示波器测量**：`探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`；版本边界：示波器；备注：探头带宽/衰减；地线环路；高压差分/隔离安全；失败时先看首个 error/日志，不要反复盲目重试。
7. **MSP430 构建/烧录**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug 0.25；说明：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动。
8. **擦除恢复** — 执行 `esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`（各平台官方工具）；操作要点：提前备份与演练；保留恢复模式；执行前确认端口/目标/权限与环境变量。
9. **固件格式/地址**：`.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；版本边界：各平台工具链；备注：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；失败时先看首个 error/日志，不要反复盲目重试。
10. **固件格式**：命令 `.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；适用/版本：各平台工具链；说明：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID。
11. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD/BOOT0/目标供电；RDP 解锁会擦除；执行前确认端口/目标/权限与环境变量。
12. **Linux SBC 部署**：`scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`；版本边界：OpenSSH 9.x；备注：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| 擦除/恢复 | esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动 | 各平台官方工具 | 保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本 |
| 功耗测量 | PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针 | 仪器 | 断开调试器/LED；不同模式平均/峰值电流 |
| 云台/OTA 发布 | OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区 | 各平台 OTA 工具 | 升级失败恢复；密钥管理；版本兼容 |
| 示波器测量 | 探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿 | 示波器 | 探头带宽/衰减；地线环路；高压差分/隔离安全 |

## 命令 / 代码片段

```bash
# 跨平台引脚复用与电气 常用命令片段（按本表顺序执行）
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# 擦除/恢复 | 各平台官方工具
esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
# 功耗测量 | 仪器
PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针
# 云台/OTA 发布 | 各平台 OTA 工具
OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区
```

## 使用与核验建议

排查跨平台引脚复用与电气的「ESP32 构建/烧录」问题时，先对照本表确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：target/串口/BOOT/权限；USB Serial-JTAG vs UART0。
- 边界条件：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「ESP32 构建/烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ESP32 构建/烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-pin-toolchain-001](./r01-cross-pin-toolchain-001.md)

---

**上一篇**：[跨平台引脚复用与电气工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32 / RP](./r01-cross-pin-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气模块接线速查表：电流/电压/ADC 模块（跨平台）（ESP32-S3 /](./r01-cross-pin-wiring-001.md)
