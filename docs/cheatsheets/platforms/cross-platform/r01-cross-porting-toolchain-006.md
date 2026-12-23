---
title: "跨平台移植指南+验证清单工具链命令速查表：云台/OTA 发布（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单工具链命令速查表：云台/OTA 发布；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台移植指南+验证清单工具链命令速查表：云台/OTA 发布（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **云台/OTA 发布**：命令 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`；适用/版本：各平台 OTA 工具；说明：升级失败恢复；密钥管理；版本兼容。
2. **静态检查/格式化** — 执行 `clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck`（按项目工具链）；操作要点：嵌入式编译数据库/交叉宏；不要忽略真实警告；执行前确认端口/目标/权限与环境变量。
3. **内存/栈使用分析**：`arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`；版本边界：各工具链；备注：Flash/RAM 余量/栈高水位；大库裁剪；失败时先看首个 error/日志，不要反复盲目重试。
4. **Linux 部署**：命令 `scp app user@host:/home/user/ && ssh user@host './app'`；适用/版本：OpenSSH 9.x；说明：架构/libc；systemd；权限/组。
5. **擦除/恢复** — 执行 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`（各平台官方工具）；操作要点：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；执行前确认端口/目标/权限与环境变量。
6. **万用表检查**：`通断/电压/电流/二极管档/电阻（断电）`；版本边界：万用表；备注：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨；失败时先看首个 error/日志，不要反复盲目重试。
7. **库管理/离线构建**：命令 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`；适用/版本：各工具链；说明：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
8. **ESP-IDF 构建/烧录** — 执行 `idf.py set-target esp32s3 && idf.py build && idf.py -p PORT flash monitor`（ESP-IDF v5.5.x）；操作要点：对应平台 ESP32 系列；target/串口/权限/驱动；执行前确认端口/目标/权限与环境变量。
9. **性能测量**：`GPIO 翻转+示波器；DWT CYCCNT（Cortex-M）；perf/ftrace（Linux）；msp430 EnergyTrace`；版本边界：工具/仪器；备注：避免优化掉测量代码；中断延迟/功耗实测；失败时先看首个 error/日志，不要反复盲目重试。
10. **8051 构建/下载**：命令 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；适用/版本：SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92；说明：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率。
11. **RP2040/RP2350 构建/烧录** — 执行 `cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2`（pico-sdk v2.1.x / picotool 2.x）；操作要点：BOOTSEL/UF2；RP2350 平台/架构选择；family ID；执行前确认端口/目标/权限与环境变量。
12. **CI 构建产物**：`矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`；版本边界：GitHub Actions/本地脚本；备注：缓存工具链；失败阻断；产物归档可追溯；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 云台/OTA 发布 | OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区 | 各平台 OTA 工具 | 升级失败恢复；密钥管理；版本兼容 |
| 静态检查/格式化 | clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck | 按项目工具链 | 嵌入式编译数据库/交叉宏；不要忽略真实警告 |
| 内存/栈使用分析 | arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size | 各工具链 | Flash/RAM 余量/栈高水位；大库裁剪 |
| Linux 部署 | scp app user@host:/home/user/ && ssh user@host './app' | OpenSSH 9.x | 架构/libc；systemd；权限/组 |
| 擦除/恢复 | esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动 | 各平台官方工具 | 保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖 |
| 万用表检查 | 通断/电压/电流/二极管档/电阻（断电） | 万用表 | 带电测电阻危险；共地/短路检查；5V/3.3V 电源轨 |

## 命令 / 代码片段

```bash
# 跨平台移植指南+验证清单 常用命令片段（按本表顺序执行）
# 云台/OTA 发布 | 各平台 OTA 工具
OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区
# 静态检查/格式化 | 按项目工具链
clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck
# 内存/栈使用分析 | 各工具链
arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size
# Linux 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host './app'
# 擦除/恢复 | 各平台官方工具
esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动
```

## 使用与核验建议

把本表当作跨平台移植指南+验证清单的「云台/OTA 发布」检查单：硬件上先查 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：升级失败恢复；密钥管理；版本兼容。
- 边界条件：嵌入式编译数据库/交叉宏；不要忽略真实警告。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「云台/OTA 发布」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「云台/OTA 发布」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-porting-toolchain-002](./r01-cross-porting-toolchain-002.md)

---

**上一篇**：[跨平台移植指南+验证清单工具链命令速查表：串口监控（ESP32 ↔ STM32 / RP204](./r01-cross-porting-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单工具链命令速查表：nRF Connect SDK 构建/烧录（ESP3](./r01-cross-porting-toolchain-007.md)
