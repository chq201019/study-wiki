---
title: "跨平台引脚复用与电气工具链命令速查表：通用反汇编/尺寸（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气工具链命令速查表：通用反汇编/尺寸；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气工具链命令速查表：通用反汇编/尺寸（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **通用反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`；适用/版本：GNU Arm Embedded 13.x；说明：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
2. **nRF Connect SDK 构建/烧录** — 执行 `west build -b nrf52840dk/nrf52840 app && west flash`（nRF Connect SDK v3.0.x）；操作要点：Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核；执行前确认端口/目标/权限与环境变量。
3. **网络抓包**：`tcpdump/wireshark；mosquitto_sub/MQTT 调试`；版本边界：Linux/工具；备注：无线路由器抓包；TLS 解密密钥；配网/证书；失败时先看首个 error/日志，不要反复盲目重试。
4. **库管理/离线构建**：命令 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`；适用/版本：各工具链；说明：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
5. **MSP430 编译烧录** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`（MSP430-GCC 9.3.1.11 / mspdebug 0.25）；操作要点：SBW 四线；tilib 驱动；先停 WDT；执行前确认端口/目标/权限与环境变量。
6. **AVR 编译烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份；失败时先看首个 error/日志，不要反复盲目重试。
7. **日志系统**：命令 `ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl`；适用/版本：各平台；说明：日志级别/缓冲/中断安全；生产裁剪/脱敏。
8. **8051 构建/下载** — 执行 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`（SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92）；操作要点：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率；执行前确认端口/目标/权限与环境变量。
9. **静态检查/格式化**：`clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck`；版本边界：按项目工具链；备注：嵌入式编译数据库/交叉宏；不要忽略真实警告；失败时先看首个 error/日志，不要反复盲目重试。
10. **MSP430 构建/烧录**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug 0.25；说明：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动。
11. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本；执行前确认端口/目标/权限与环境变量。
12. **功耗测量**：`PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`；版本边界：仪器；备注：断开调试器/LED；不同模式平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 通用反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf \| head -80 | GNU Arm Embedded 13.x | 各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址 |
| nRF Connect SDK 构建/烧录 | west build -b nrf52840dk/nrf52840 app && west flash | nRF Connect SDK v3.0.x | Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核 |
| 网络抓包 | tcpdump/wireshark；mosquitto_sub/MQTT 调试 | Linux/工具 | 无线路由器抓包；TLS 解密密钥；配网/证书 |
| 库管理/离线构建 | arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定 | 各工具链 | 版本固定/lockfile；离线镜像/缓存；记录 SDK commit |
| MSP430 编译烧录 | msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex" | MSP430-GCC 9.3.1.11 / mspdebug 0.25 | SBW 四线；tilib 驱动；先停 WDT |
| AVR 编译烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份 |

## 命令 / 代码片段

```bash
# 跨平台引脚复用与电气 常用命令片段（按本表顺序执行）
# 通用反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80
# nRF Connect SDK 构建/烧录 | nRF Connect SDK v3.0.x
west build -b nrf52840dk/nrf52840 app && west flash
# 网络抓包 | Linux/工具
tcpdump/wireshark；mosquitto_sub/MQTT 调试
# 库管理/离线构建 | 各工具链
arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定
# MSP430 编译烧录 | MSP430-GCC 9.3.1.11 / mspdebug 0.25
msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"
```

## 使用与核验建议

在 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 上落实「通用反汇编/尺寸」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
- 边界条件：Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「通用反汇编/尺寸」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「通用反汇编/尺寸」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-pin-toolchain-006](./r01-cross-pin-toolchain-006.md)

---

**上一篇**：[跨平台引脚复用与电气工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32](./r01-cross-pin-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气工具链命令速查表：MSP430 构建/烧录（ESP32-S3 / STM3](./r01-cross-pin-toolchain-004.md)
