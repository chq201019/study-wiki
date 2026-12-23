---
title: "跨平台外设/寄存器对照工具链命令速查表：擦除恢复（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照工具链命令速查表：擦除恢复；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台外设/寄存器对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 / 官方 TRM / Reference Manual 2026-12 核验版"
sources:
  - "ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet"
  - "nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet"
  - "MSP430F5xx User's Guide SLAU208Q / RK3568 TRM"
  - "跨平台外设/寄存器对照 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台外设/寄存器对照工具链命令速查表：擦除恢复（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **擦除恢复**：命令 `esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`；适用/版本：各平台官方工具；说明：提前备份与演练；保留恢复模式。
2. **8051 构建/下载** — 执行 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`（SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92）；操作要点：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率；执行前确认端口/目标/权限与环境变量。
3. **静态检查/格式化**：`clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck`；版本边界：按项目工具链；备注：嵌入式编译数据库/交叉宏；不要忽略真实警告；失败时先看首个 error/日志，不要反复盲目重试。
4. **网络抓包**：命令 `tcpdump/wireshark；mosquitto_sub/MQTT 调试`；适用/版本：Linux/工具；说明：无线路由器抓包；TLS 解密密钥；配网/证书。
5. **日志系统** — 执行 `ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl`（各平台）；操作要点：日志级别/缓冲/中断安全；生产裁剪/脱敏；执行前确认端口/目标/权限与环境变量。
6. **调试接口对比**：`ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART`；版本边界：各平台文档；备注：接线/电平/驱动/权限/目标供电；先共地再接信号；失败时先看首个 error/日志，不要反复盲目重试。
7. **版本固定/CI**：命令 `# 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag`；适用/版本：各平台工具链；说明：避免环境漂移；CI 中实现 build+size+lint+烧录 smoke test。
8. **固件格式/地址** — 执行 `.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`（各平台工具链）；操作要点：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；执行前确认端口/目标/权限与环境变量。
9. **MSP430 构建/烧录**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug 0.25；备注：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动；失败时先看首个 error/日志，不要反复盲目重试。
10. **擦除/恢复**：命令 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；适用/版本：各平台官方工具；说明：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖。
11. **反汇编/尺寸** — 执行 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`（GNU Arm Embedded 13.x）；操作要点：各平台前缀不同；查 Flash/RAM/崩溃 PC；执行前确认端口/目标/权限与环境变量。
12. **GDB/调试**：`arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 擦除恢复 | esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动 | 各平台官方工具 | 提前备份与演练；保留恢复模式 |
| 8051 构建/下载 | sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex | SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92 | 冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率 |
| 静态检查/格式化 | clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck | 按项目工具链 | 嵌入式编译数据库/交叉宏；不要忽略真实警告 |
| 网络抓包 | tcpdump/wireshark；mosquitto_sub/MQTT 调试 | Linux/工具 | 无线路由器抓包；TLS 解密密钥；配网/证书 |
| 日志系统 | ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl | 各平台 | 日志级别/缓冲/中断安全；生产裁剪/脱敏 |
| 调试接口对比 | ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART | 各平台文档 | 接线/电平/驱动/权限/目标供电；先共地再接信号 |

## 命令 / 代码片段

```bash
# 跨平台外设/寄存器对照 常用命令片段（按本表顺序执行）
# 擦除恢复 | 各平台官方工具
esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动
# 8051 构建/下载 | SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92
sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex
# 静态检查/格式化 | 按项目工具链
clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck
# 网络抓包 | Linux/工具
tcpdump/wireshark；mosquitto_sub/MQTT 调试
# 日志系统 | 各平台
ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl
```

## 使用与核验建议

排查跨平台外设/寄存器对照的「擦除恢复」问题时，先对照本表确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：提前备份与演练；保留恢复模式。
- 边界条件：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「擦除恢复」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「擦除恢复」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet
- MSP430F5xx User's Guide SLAU208Q / RK3568 TRM
- 跨平台外设/寄存器对照官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-peripheral-toolchain-003](./r01-cross-peripheral-toolchain-003.md)

---

**上一篇**：[跨平台外设/寄存器对照移植/验证速查表：从 ATmega328P 迁到 RP2040：工具链与](./r01-cross-peripheral-porting-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照工具链命令速查表：通用 GDB/调试（ESP32-S3 / STM32F](./r01-cross-peripheral-toolchain-002.md)
