---
title: "ESP32 classic 工具链命令速查表：工程配置（ESP32-WROVER-E）"
description: "ESP32 classic 工具链命令速查表：工程配置；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ESP32 classic 工具链命令速查表：工程配置（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工程配置**：命令 `idf.py menuconfig`；适用/版本：ESP-IDF v5.5.x；说明：修改 Wi-Fi/串口/分区/PSRAM/FreeRTOS；保存到 sdkconfig。
2. **烧录并监控** — 执行 `idf.py -p /dev/ttyUSB0 flash monitor`（ESP-IDF v5.5.x）；操作要点：退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同；执行前确认端口/目标/权限与环境变量。
3. **设置目标芯片**：`idf.py set-target esp32`；版本边界：ESP-IDF v5.5.x；备注：切换 target 后清理旧 build；不同型号外设/分区配置不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **Arduino CLI 烧录/串口**：命令 `arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200`；适用/版本：arduino-esp32 3.3.x；说明：Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB。
5. **仅烧录 app** — 执行 `idf.py -p /dev/ttyUSB0 app-flash`（ESP-IDF v5.5.x）；操作要点：只更新应用不写 bootloader/分区表；适合调试迭代；执行前确认端口/目标/权限与环境变量。
6. **串口监控**：`idf.py -p /dev/ttyUSB0 monitor`；版本边界：ESP-IDF v5.5.x；备注：波特率默认 115200；日志乱码查波特率/晶振/板卡选择；失败时先看首个 error/日志，不要反复盲目重试。
7. **擦除整片 Flash**：命令 `idf.py -p /dev/ttyUSB0 erase-flash`；适用/版本：ESP-IDF v5.5.x；说明：清空 NVS/OTA/分区；量产/救砖前备份重要数据。
8. **esptool 擦除** — 执行 `esptool.py --chip auto -p /dev/ttyUSB0 erase_flash`（esptool v4.x）；操作要点：清空整片 Flash；之后需重新烧录 bootloader/分区表/app；执行前确认端口/目标/权限与环境变量。
9. **创建工程**：`idf.py create-project -n my_app`；版本边界：ESP-IDF v5.5.x；备注：生成最小 CMake 工程；从 examples 拷贝更实用；失败时先看首个 error/日志，不要反复盲目重试。
10. **PlatformIO**：命令 `pio run -e esp32dev -t upload && pio device monitor -b 115200`；适用/版本：PlatformIO Core 6.x；说明：platformio.ini 配置 board/framework/upload_port；库依赖锁定版本。
11. **esptool 识别芯片** — 执行 `esptool.py --chip auto -p /dev/ttyUSB0 chip_id`（esptool v4.x）；操作要点：确认芯片型号/串口连接；连接失败检查 BOOT/strapping 与驱动；执行前确认端口/目标/权限与环境变量。
12. **eFuse 汇总**：`esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac`；版本边界：esptool v4.x / idf.py efuse-summary；备注：查看 eFuse 校准/安全配置；不要随意写 eFuse（不可逆）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 工程配置 | idf.py menuconfig | ESP-IDF v5.5.x | 修改 Wi-Fi/串口/分区/PSRAM/FreeRTOS；保存到 sdkconfig |
| 烧录并监控 | idf.py -p /dev/ttyUSB0 flash monitor | ESP-IDF v5.5.x | 退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同 |
| 设置目标芯片 | idf.py set-target esp32 | ESP-IDF v5.5.x | 切换 target 后清理旧 build；不同型号外设/分区配置不同 |
| Arduino CLI 烧录/串口 | arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200 | arduino-esp32 3.3.x | Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB |
| 仅烧录 app | idf.py -p /dev/ttyUSB0 app-flash | ESP-IDF v5.5.x | 只更新应用不写 bootloader/分区表；适合调试迭代 |
| 串口监控 | idf.py -p /dev/ttyUSB0 monitor | ESP-IDF v5.5.x | 波特率默认 115200；日志乱码查波特率/晶振/板卡选择 |

## 命令 / 代码片段

```bash
# ESP32 classic 常用命令片段（按本表顺序执行）
# 工程配置 | ESP-IDF v5.5.x
idf.py menuconfig
# 烧录并监控 | ESP-IDF v5.5.x
idf.py -p /dev/ttyUSB0 flash monitor
# 设置目标芯片 | ESP-IDF v5.5.x
idf.py set-target esp32
# Arduino CLI 烧录/串口 | arduino-esp32 3.3.x
arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
# 仅烧录 app | ESP-IDF v5.5.x
idf.py -p /dev/ttyUSB0 app-flash
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32 classic 的「工程配置」往往牵涉时钟、复用与电平三处约束，ESP32-WROVER-E 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：修改 Wi-Fi/串口/分区/PSRAM/FreeRTOS；保存到 sdkconfig。
- 边界条件：退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「工程配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「工程配置」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash
- ESP32 classic 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-esp32-classic-toolchain-008](./r01-esp32-classic-toolchain-008.md)

---

**上一篇**：[ESP32 classic 工具链命令速查表：擦除整片 Flash（ESP32-WROOM-32](./r01-esp32-classic-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 工具链命令速查表：esptool 读 MAC（ESP32-DevKi](./r01-esp32-classic-toolchain-003.md)
