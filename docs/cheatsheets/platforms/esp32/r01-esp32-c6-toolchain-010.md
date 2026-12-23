---
title: "ESP32-C6 工具链命令速查表：仅烧录 app（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 工具链命令速查表：仅烧录 app；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ESP32-C6 工具链命令速查表：仅烧录 app（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **仅烧录 app**：命令 `idf.py -p /dev/ttyACM0 app-flash`；适用/版本：ESP-IDF v5.5.x；说明：只更新应用不写 bootloader/分区表；适合调试迭代。
2. **设置目标芯片** — 执行 `idf.py set-target esp32c6`（ESP-IDF v5.5.x）；操作要点：切换 target 后清理旧 build；不同型号外设/分区配置不同；执行前确认端口/目标/权限与环境变量。
3. **擦除整片 Flash**：`idf.py -p /dev/ttyACM0 erase-flash`；版本边界：ESP-IDF v5.5.x；备注：清空 NVS/OTA/分区；量产/救砖前备份重要数据；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看 Flash/内存大小**：命令 `idf.py size && idf.py size-components`；适用/版本：ESP-IDF v5.5.x；说明：对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区。
5. **创建工程** — 执行 `idf.py create-project -n my_app`（ESP-IDF v5.5.x）；操作要点：生成最小 CMake 工程；从 examples 拷贝更实用；执行前确认端口/目标/权限与环境变量。
6. **Arduino CLI 烧录/串口**：`arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200`；版本边界：arduino-esp32 3.3.x；备注：Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB；失败时先看首个 error/日志，不要反复盲目重试。
7. **esptool 读 MAC**：命令 `esptool.py --chip auto -p /dev/ttyUSB0 read_mac`；适用/版本：esptool v4.x；说明：核对 eFuse MAC；注意不要覆盖出厂校准区。
8. **工程配置** — 执行 `idf.py menuconfig`（ESP-IDF v5.5.x）；操作要点：修改 Wi-Fi/串口/分区/PSRAM/FreeRTOS；保存到 sdkconfig；执行前确认端口/目标/权限与环境变量。
9. **esptool 读 Flash**：`esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin`；版本边界：esptool v4.x；备注：救砖/备份分区；大容量读取慢，检查串口稳定；失败时先看首个 error/日志，不要反复盲目重试。
10. **烧录分区表/引导**：命令 `idf.py -p /dev/ttyACM0 partition-table-flash bootloader-flash`；适用/版本：ESP-IDF v5.5.x；说明：分区表/bootloader 变更后必须烧录；否则启动失败。
11. **Arduino CLI 编译** — 执行 `arduino-cli compile --fqbn esp32:esp32:esp32s3 .`（arduino-esp32 3.3.x）；操作要点：板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装；执行前确认端口/目标/权限与环境变量。
12. **esptool 识别芯片**：`esptool.py --chip auto -p /dev/ttyUSB0 chip_id`；版本边界：esptool v4.x；备注：确认芯片型号/串口连接；连接失败检查 BOOT/strapping 与驱动；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 仅烧录 app | idf.py -p /dev/ttyACM0 app-flash | ESP-IDF v5.5.x | 只更新应用不写 bootloader/分区表；适合调试迭代 |
| 设置目标芯片 | idf.py set-target esp32c6 | ESP-IDF v5.5.x | 切换 target 后清理旧 build；不同型号外设/分区配置不同 |
| 擦除整片 Flash | idf.py -p /dev/ttyACM0 erase-flash | ESP-IDF v5.5.x | 清空 NVS/OTA/分区；量产/救砖前备份重要数据 |
| 查看 Flash/内存大小 | idf.py size && idf.py size-components | ESP-IDF v5.5.x | 对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区 |
| 创建工程 | idf.py create-project -n my_app | ESP-IDF v5.5.x | 生成最小 CMake 工程；从 examples 拷贝更实用 |
| Arduino CLI 烧录/串口 | arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200 | arduino-esp32 3.3.x | Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB |

## 命令 / 代码片段

```bash
# ESP32-C6 常用命令片段（按本表顺序执行）
# 仅烧录 app | ESP-IDF v5.5.x
idf.py -p /dev/ttyACM0 app-flash
# 设置目标芯片 | ESP-IDF v5.5.x
idf.py set-target esp32c6
# 擦除整片 Flash | ESP-IDF v5.5.x
idf.py -p /dev/ttyACM0 erase-flash
# 查看 Flash/内存大小 | ESP-IDF v5.5.x
idf.py size && idf.py size-components
# 创建工程 | ESP-IDF v5.5.x
idf.py create-project -n my_app
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-C6「仅烧录 app」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-C6-DevKitC-1 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：只更新应用不写 bootloader/分区表；适合调试迭代。
- 边界条件：切换 target 后清理旧 build；不同型号外设/分区配置不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「仅烧录 app」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「仅烧录 app」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6
- ESP32-C6 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-esp32-c6-toolchain-001](./r01-esp32-c6-toolchain-001.md)

---

**上一篇**：[ESP32-C6 工具链命令速查表：esptool 写 Flash（ESP32-C6-WROOM](./r01-esp32-c6-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-WROOM](./r01-esp32-c6-wiring-001.md)
