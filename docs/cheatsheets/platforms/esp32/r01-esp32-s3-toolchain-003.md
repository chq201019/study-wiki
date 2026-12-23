---
title: "ESP32-S3 工具链命令速查表：仅烧录 app（ESP32-S3-DevKitM-1）"
description: "ESP32-S3 工具链命令速查表：仅烧录 app；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ESP32-S3 工具链命令速查表：仅烧录 app（ESP32-S3-DevKitM-1）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **仅烧录 app**：命令 `idf.py -p /dev/ttyACM0 app-flash`；适用/版本：ESP-IDF v5.5.x；说明：只更新应用不写 bootloader/分区表；适合调试迭代。
2. **烧录分区表/引导** — 执行 `idf.py -p /dev/ttyACM0 partition-table-flash bootloader-flash`（ESP-IDF v5.5.x）；操作要点：分区表/bootloader 变更后必须烧录；否则启动失败；执行前确认端口/目标/权限与环境变量。
3. **擦除整片 Flash**：`idf.py -p /dev/ttyACM0 erase-flash`；版本边界：ESP-IDF v5.5.x；备注：清空 NVS/OTA/分区；量产/救砖前备份重要数据；失败时先看首个 error/日志，不要反复盲目重试。
4. **安装/版本检查**：命令 `idf.py --version && python3 --version`；适用/版本：ESP-IDF v5.5.x；说明：确认 IDF 环境变量已 source export.sh；Python 3.10+ 虚拟环境。
5. **查看 Flash/内存大小** — 执行 `idf.py size && idf.py size-components`（ESP-IDF v5.5.x）；操作要点：对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区；执行前确认端口/目标/权限与环境变量。
6. **串口监控**：`idf.py -p /dev/ttyACM0 monitor`；版本边界：ESP-IDF v5.5.x；备注：波特率默认 115200；日志乱码查波特率/晶振/板卡选择；失败时先看首个 error/日志，不要反复盲目重试。
7. **esptool 擦除**：命令 `esptool.py --chip auto -p /dev/ttyUSB0 erase_flash`；适用/版本：esptool v4.x；说明：清空整片 Flash；之后需重新烧录 bootloader/分区表/app。
8. **esptool 读 Flash** — 执行 `esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin`（esptool v4.x）；操作要点：救砖/备份分区；大容量读取慢，检查串口稳定；执行前确认端口/目标/权限与环境变量。
9. **Arduino CLI 编译**：`arduino-cli compile --fqbn esp32:esp32:esp32s3 .`；版本边界：arduino-esp32 3.3.x；备注：板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装；失败时先看首个 error/日志，不要反复盲目重试。
10. **Arduino CLI 烧录/串口**：命令 `arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200`；适用/版本：arduino-esp32 3.3.x；说明：Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB。
11. **创建工程** — 执行 `idf.py create-project -n my_app`（ESP-IDF v5.5.x）；操作要点：生成最小 CMake 工程；从 examples 拷贝更实用；执行前确认端口/目标/权限与环境变量。
12. **烧录并监控**：`idf.py -p /dev/ttyACM0 flash monitor`；版本边界：ESP-IDF v5.5.x；备注：退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 仅烧录 app | idf.py -p /dev/ttyACM0 app-flash | ESP-IDF v5.5.x | 只更新应用不写 bootloader/分区表；适合调试迭代 |
| 烧录分区表/引导 | idf.py -p /dev/ttyACM0 partition-table-flash bootloader-flash | ESP-IDF v5.5.x | 分区表/bootloader 变更后必须烧录；否则启动失败 |
| 擦除整片 Flash | idf.py -p /dev/ttyACM0 erase-flash | ESP-IDF v5.5.x | 清空 NVS/OTA/分区；量产/救砖前备份重要数据 |
| 安装/版本检查 | idf.py --version && python3 --version | ESP-IDF v5.5.x | 确认 IDF 环境变量已 source export.sh；Python 3.10+ 虚拟环境 |
| 查看 Flash/内存大小 | idf.py size && idf.py size-components | ESP-IDF v5.5.x | 对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区 |
| 串口监控 | idf.py -p /dev/ttyACM0 monitor | ESP-IDF v5.5.x | 波特率默认 115200；日志乱码查波特率/晶振/板卡选择 |

## 命令 / 代码片段

```bash
# ESP32-S3 常用命令片段（按本表顺序执行）
# 仅烧录 app | ESP-IDF v5.5.x
idf.py -p /dev/ttyACM0 app-flash
# 烧录分区表/引导 | ESP-IDF v5.5.x
idf.py -p /dev/ttyACM0 partition-table-flash bootloader-flash
# 擦除整片 Flash | ESP-IDF v5.5.x
idf.py -p /dev/ttyACM0 erase-flash
# 安装/版本检查 | ESP-IDF v5.5.x
idf.py --version && python3 --version
# 查看 Flash/内存大小 | ESP-IDF v5.5.x
idf.py size && idf.py size-components
```

## 使用与核验建议

用于 ESP32-S3 项目评审时，可按「仅烧录 app」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3-DevKitM-1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：只更新应用不写 bootloader/分区表；适合调试迭代。
- 边界条件：分区表/bootloader 变更后必须烧录；否则启动失败。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「仅烧录 app」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「仅烧录 app」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- ESP32-S3 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-esp32-s3-toolchain-013](./r01-esp32-s3-toolchain-013.md)

---

**上一篇**：[ESP32-S3 工具链命令速查表：安装/版本检查（ESP32-S3-DevKitC-1 · R](./r01-esp32-s3-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 工具链命令速查表：esptool 读 Flash（ESP32-S3-Zero](./r01-esp32-s3-toolchain-004.md)
