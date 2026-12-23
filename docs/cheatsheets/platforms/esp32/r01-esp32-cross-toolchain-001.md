---
title: "ESP32 家族跨型号工具链命令速查表：Arduino CLI 编译（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号工具链命令速查表：Arduino CLI 编译；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 家族跨型号 / ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 / ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides"
  - "Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）"
  - "ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6"
  - "ESP32 家族跨型号 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ESP32 家族跨型号工具链命令速查表：Arduino CLI 编译（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Arduino CLI 编译**：命令 `arduino-cli compile --fqbn esp32:esp32:esp32s3 .`；适用/版本：arduino-esp32 3.3.x；说明：板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装。
2. **esptool 读 Flash** — 执行 `esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin`（esptool v4.x）；操作要点：救砖/备份分区；大容量读取慢，检查串口稳定；执行前确认端口/目标/权限与环境变量。
3. **创建工程**：`idf.py create-project -n my_app`；版本边界：ESP-IDF v5.5.x；备注：生成最小 CMake 工程；从 examples 拷贝更实用；失败时先看首个 error/日志，不要反复盲目重试。
4. **设置目标芯片**：命令 `idf.py set-target esp32s3`；适用/版本：ESP-IDF v5.5.x；说明：切换 target 后清理旧 build；不同型号外设/分区配置不同。
5. **全量构建** — 执行 `idf.py build`（ESP-IDF v5.5.x）；操作要点：首次构建慢；查看 Flash/RAM 占用；构建失败先看首个 error；执行前确认端口/目标/权限与环境变量。
6. **esptool 写 Flash**：`esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin`；版本边界：esptool v4.x；备注：偏移地址与分区表一致；写前确认芯片/Flash 模式与频率；失败时先看首个 error/日志，不要反复盲目重试。
7. **烧录并监控**：命令 `idf.py -p /dev/ttyUSB0 flash monitor`；适用/版本：ESP-IDF v5.5.x；说明：退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同。
8. **配置另存/对比** — 执行 `idf.py save-defconfig && idf.py menuconfig`（ESP-IDF v5.5.x）；操作要点：保存 sdkconfig.defaults 便于复现；注意不要提交本机路径；执行前确认端口/目标/权限与环境变量。
9. **擦除整片 Flash**：`idf.py -p /dev/ttyUSB0 erase-flash`；版本边界：ESP-IDF v5.5.x；备注：清空 NVS/OTA/分区；量产/救砖前备份重要数据；失败时先看首个 error/日志，不要反复盲目重试。
10. **仅烧录 app**：命令 `idf.py -p /dev/ttyUSB0 app-flash`；适用/版本：ESP-IDF v5.5.x；说明：只更新应用不写 bootloader/分区表；适合调试迭代。
11. **增量/清理构建** — 执行 `idf.py build && idf.py fullclean`（ESP-IDF v5.5.x）；操作要点：target/配置改动后 fullclean 再 build；不要手删 build 内单个文件；执行前确认端口/目标/权限与环境变量。
12. **esptool 识别芯片**：`esptool.py --chip auto -p /dev/ttyUSB0 chip_id`；版本边界：esptool v4.x；备注：确认芯片型号/串口连接；连接失败检查 BOOT/strapping 与驱动；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Arduino CLI 编译 | arduino-cli compile --fqbn esp32:esp32:esp32s3 . | arduino-esp32 3.3.x | 板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装 |
| esptool 读 Flash | esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin | esptool v4.x | 救砖/备份分区；大容量读取慢，检查串口稳定 |
| 创建工程 | idf.py create-project -n my_app | ESP-IDF v5.5.x | 生成最小 CMake 工程；从 examples 拷贝更实用 |
| 设置目标芯片 | idf.py set-target esp32s3 | ESP-IDF v5.5.x | 切换 target 后清理旧 build；不同型号外设/分区配置不同 |
| 全量构建 | idf.py build | ESP-IDF v5.5.x | 首次构建慢；查看 Flash/RAM 占用；构建失败先看首个 error |
| esptool 写 Flash | esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin | esptool v4.x | 偏移地址与分区表一致；写前确认芯片/Flash 模式与频率 |

## 命令 / 代码片段

```bash
# ESP32 家族跨型号 常用命令片段（按本表顺序执行）
# Arduino CLI 编译 | arduino-esp32 3.3.x
arduino-cli compile --fqbn esp32:esp32:esp32s3 .
# esptool 读 Flash | esptool v4.x
esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin
# 创建工程 | ESP-IDF v5.5.x
idf.py create-project -n my_app
# 设置目标芯片 | ESP-IDF v5.5.x
idf.py set-target esp32s3
# 全量构建 | ESP-IDF v5.5.x
idf.py build
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32 家族跨型号「Arduino CLI 编译」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装。
- 边界条件：救砖/备份分区；大容量读取慢，检查串口稳定。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「Arduino CLI 编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Arduino CLI 编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）
- ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6
- ESP32 家族跨型号官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-esp32-cross-toolchain-002](./r01-esp32-cross-toolchain-002.md)

---

**上一篇**：[ESP32 家族跨型号移植/验证速查表：从 ESP32-S3 迁到 STM32F4：UART/](./r01-esp32-cross-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号工具链命令速查表：擦除整片 Flash（ESP32 classic /](./r01-esp32-cross-toolchain-002.md)
