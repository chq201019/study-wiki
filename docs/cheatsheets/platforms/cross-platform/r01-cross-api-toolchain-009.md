---
title: "跨平台 API 对照工具链命令速查表：8051 编译下载（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照工具链命令速查表：8051 编译下载；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照工具链命令速查表：8051 编译下载（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **8051 编译下载**：命令 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；适用/版本：SDCC 4.4.0 / stcgal 1.6；说明：冷启动握手；P3.0/P3.1；型号/选项。
2. **功耗测量** — 执行 `PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`（仪器）；操作要点：断开调试器/LED；不同模式平均/峰值电流；执行前确认端口/目标/权限与环境变量。
3. **ESP32 构建/烧录**：`idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`；版本边界：ESP-IDF v5.5.x；备注：target/串口/BOOT/权限；USB Serial-JTAG vs UART0；失败时先看首个 error/日志，不要反复盲目重试。
4. **调试接口**：命令 `ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART`；适用/版本：各平台文档；说明：共地/电平/驱动/权限；调试锁定风险。
5. **固件格式** — 执行 `.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`（各平台工具链）；操作要点：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID；执行前确认端口/目标/权限与环境变量。
6. **网络抓包**：`tcpdump/wireshark；mosquitto_sub/MQTT 调试`；版本边界：Linux/工具；备注：无线路由器抓包；TLS 解密密钥；配网/证书；失败时先看首个 error/日志，不要反复盲目重试。
7. **库管理/离线构建**：命令 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`；适用/版本：各工具链；说明：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
8. **MSP430 构建/烧录** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`（MSP430-GCC 9.3.1.11 / mspdebug 0.25）；操作要点：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动；执行前确认端口/目标/权限与环境变量。
9. **示波器测量**：`探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`；版本边界：示波器；备注：探头带宽/衰减；地线环路；高压差分/隔离安全；失败时先看首个 error/日志，不要反复盲目重试。
10. **版本固定/CI**：命令 `# 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag`；适用/版本：各平台工具链；说明：避免环境漂移；CI 中实现 build+size+lint+烧录 smoke test。
11. **内存/栈使用分析** — 执行 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`（各工具链）；操作要点：Flash/RAM 余量/栈高水位；大库裁剪；执行前确认端口/目标/权限与环境变量。
12. **擦除/恢复**：`esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；版本边界：各平台官方工具；备注：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 8051 编译下载 | sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex | SDCC 4.4.0 / stcgal 1.6 | 冷启动握手；P3.0/P3.1；型号/选项 |
| 功耗测量 | PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针 | 仪器 | 断开调试器/LED；不同模式平均/峰值电流 |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| 调试接口 | ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART | 各平台文档 | 共地/电平/驱动/权限；调试锁定风险 |
| 固件格式 | .elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex | 各平台工具链 | 烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID |
| 网络抓包 | tcpdump/wireshark；mosquitto_sub/MQTT 调试 | Linux/工具 | 无线路由器抓包；TLS 解密密钥；配网/证书 |

## 命令 / 代码片段

```bash
# 跨平台 API 对照 常用命令片段（按本表顺序执行）
# 8051 编译下载 | SDCC 4.4.0 / stcgal 1.6
sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex
# 功耗测量 | 仪器
PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# 调试接口 | 各平台文档
ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART
# 固件格式 | 各平台工具链
.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex
```

## 使用与核验建议

本页聚焦跨平台 API 对照的「8051 编译下载」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：冷启动握手；P3.0/P3.1；型号/选项。
- 边界条件：断开调试器/LED；不同模式平均/峰值电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L0 迁到 MSP430G2 LaunchPad 时：先核对目标平台 Pin Definitions/设备树中与「8051 编译下载」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「8051 编译下载」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-api-toolchain-007](./r01-cross-api-toolchain-007.md)

---

**上一篇**：[跨平台 API 对照工具链命令速查表：日志系统（ESP32-S3 / STM32F4 / RP](./r01-cross-api-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（ES](./r01-cross-api-wiring-001.md)
