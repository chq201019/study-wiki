---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 写 Flash（ESP32-C5）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 写 Flash；适用 ESP32-C5 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 写 Flash（ESP32-C5）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C5）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C5（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **esptool 写 Flash**：命令 `esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin`；适用/版本：esptool v4.x；说明：偏移地址与分区表一致；写前确认芯片/Flash 模式与频率。
2. **esptool 擦除** — 执行 `esptool.py --chip auto -p /dev/ttyUSB0 erase_flash`（esptool v4.x）；操作要点：清空整片 Flash；之后需重新烧录 bootloader/分区表/app；执行前确认端口/目标/权限与环境变量。
3. **工程配置**：`idf.py menuconfig`；版本边界：ESP-IDF v5.5.x；备注：修改 Wi-Fi/串口/分区/PSRAM/FreeRTOS；保存到 sdkconfig；失败时先看首个 error/日志，不要反复盲目重试。
4. **全量构建**：命令 `idf.py build`；适用/版本：ESP-IDF v5.5.x；说明：首次构建慢；查看 Flash/RAM 占用；构建失败先看首个 error。
5. **esptool 读 Flash** — 执行 `esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin`（esptool v4.x）；操作要点：救砖/备份分区；大容量读取慢，检查串口稳定；执行前确认端口/目标/权限与环境变量。
6. **烧录并监控**：`idf.py -p /dev/ttyUSB0 flash monitor`；版本边界：ESP-IDF v5.5.x；备注：退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同；失败时先看首个 error/日志，不要反复盲目重试。
7. **增量/清理构建**：命令 `idf.py build && idf.py fullclean`；适用/版本：ESP-IDF v5.5.x；说明：target/配置改动后 fullclean 再 build；不要手删 build 内单个文件。
8. **查看 Flash/内存大小** — 执行 `idf.py size && idf.py size-components`（ESP-IDF v5.5.x）；操作要点：对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区；执行前确认端口/目标/权限与环境变量。
9. **esptool 读 MAC**：`esptool.py --chip auto -p /dev/ttyUSB0 read_mac`；版本边界：esptool v4.x；备注：核对 eFuse MAC；注意不要覆盖出厂校准区；失败时先看首个 error/日志，不要反复盲目重试。
10. **eFuse 汇总**：命令 `esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac`；适用/版本：esptool v4.x / idf.py efuse-summary；说明：查看 eFuse 校准/安全配置；不要随意写 eFuse（不可逆）。
11. **配置另存/对比** — 执行 `idf.py save-defconfig && idf.py menuconfig`（ESP-IDF v5.5.x）；操作要点：保存 sdkconfig.defaults 便于复现；注意不要提交本机路径；执行前确认端口/目标/权限与环境变量。
12. **GDB 调试**：`xtensa-esp32-elf-gdb build/my_app.elf`；版本边界：ESP-IDF v5.5.x；备注：S3/S2 用 xtensa-esp-elf-gdb；C3/C6 用 riscv32-esp-elf-gdb；连接 OpenOCD 端口 3333；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| esptool 写 Flash | esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin | esptool v4.x | 偏移地址与分区表一致；写前确认芯片/Flash 模式与频率 |
| esptool 擦除 | esptool.py --chip auto -p /dev/ttyUSB0 erase_flash | esptool v4.x | 清空整片 Flash；之后需重新烧录 bootloader/分区表/app |
| 工程配置 | idf.py menuconfig | ESP-IDF v5.5.x | 修改 Wi-Fi/串口/分区/PSRAM/FreeRTOS；保存到 sdkconfig |
| 全量构建 | idf.py build | ESP-IDF v5.5.x | 首次构建慢；查看 Flash/RAM 占用；构建失败先看首个 error |
| esptool 读 Flash | esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin | esptool v4.x | 救砖/备份分区；大容量读取慢，检查串口稳定 |
| 烧录并监控 | idf.py -p /dev/ttyUSB0 flash monitor | ESP-IDF v5.5.x | 退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同 |

## 命令 / 代码片段

```bash
# ESP32-C2/C5/C61/H2/P4 常用命令片段（按本表顺序执行）
# esptool 写 Flash | esptool v4.x
esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin
# esptool 擦除 | esptool v4.x
esptool.py --chip auto -p /dev/ttyUSB0 erase_flash
# 工程配置 | ESP-IDF v5.5.x
idf.py menuconfig
# 全量构建 | ESP-IDF v5.5.x
idf.py build
# esptool 读 Flash | esptool v4.x
esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-C2/C5/C61/H2/P4 的「esptool 写 Flash」往往牵涉时钟、复用与电平三处约束，ESP32-C5 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：偏移地址与分区表一致；写前确认芯片/Flash 模式与频率。
- 边界条件：清空整片 Flash；之后需重新烧录 bootloader/分区表/app。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「esptool 写 Flash」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「esptool 写 Flash」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-esp32-others-toolchain-005](./r01-esp32-others-toolchain-005.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 工具链命令速查表：全量构建（ESP32-C2 · R](./r01-esp32-others-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 读 Flash（E](./r01-esp32-others-toolchain-008.md)
