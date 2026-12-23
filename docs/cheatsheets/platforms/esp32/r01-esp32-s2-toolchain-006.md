---
title: "ESP32-S2 工具链命令速查表：查看 Flash/内存大小（ESP32-S2-Saola-1）"
description: "ESP32-S2 工具链命令速查表：查看 Flash/内存大小；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ESP32-S2 工具链命令速查表：查看 Flash/内存大小（ESP32-S2-Saola-1）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看 Flash/内存大小**：命令 `idf.py size && idf.py size-components`；适用/版本：ESP-IDF v5.5.x；说明：对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区。
2. **Arduino CLI 烧录/串口** — 执行 `arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200`（arduino-esp32 3.3.x）；操作要点：Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB；执行前确认端口/目标/权限与环境变量。
3. **Arduino CLI 编译**：`arduino-cli compile --fqbn esp32:esp32:esp32s3 .`；版本边界：arduino-esp32 3.3.x；备注：板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装；失败时先看首个 error/日志，不要反复盲目重试。
4. **esptool 写 Flash**：命令 `esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin`；适用/版本：esptool v4.x；说明：偏移地址与分区表一致；写前确认芯片/Flash 模式与频率。
5. **配置另存/对比** — 执行 `idf.py save-defconfig && idf.py menuconfig`（ESP-IDF v5.5.x）；操作要点：保存 sdkconfig.defaults 便于复现；注意不要提交本机路径；执行前确认端口/目标/权限与环境变量。
6. **创建工程**：`idf.py create-project -n my_app`；版本边界：ESP-IDF v5.5.x；备注：生成最小 CMake 工程；从 examples 拷贝更实用；失败时先看首个 error/日志，不要反复盲目重试。
7. **esptool 读 Flash**：命令 `esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin`；适用/版本：esptool v4.x；说明：救砖/备份分区；大容量读取慢，检查串口稳定。
8. **串口监控** — 执行 `idf.py -p /dev/ttyUSB0 monitor`（ESP-IDF v5.5.x）；操作要点：波特率默认 115200；日志乱码查波特率/晶振/板卡选择；执行前确认端口/目标/权限与环境变量。
9. **增量/清理构建**：`idf.py build && idf.py fullclean`；版本边界：ESP-IDF v5.5.x；备注：target/配置改动后 fullclean 再 build；不要手删 build 内单个文件；失败时先看首个 error/日志，不要反复盲目重试。
10. **工程配置**：命令 `idf.py menuconfig`；适用/版本：ESP-IDF v5.5.x；说明：修改 Wi-Fi/串口/分区/PSRAM/FreeRTOS；保存到 sdkconfig。
11. **擦除整片 Flash** — 执行 `idf.py -p /dev/ttyUSB0 erase-flash`（ESP-IDF v5.5.x）；操作要点：清空 NVS/OTA/分区；量产/救砖前备份重要数据；执行前确认端口/目标/权限与环境变量。
12. **PlatformIO**：`pio run -e esp32dev -t upload && pio device monitor -b 115200`；版本边界：PlatformIO Core 6.x；备注：platformio.ini 配置 board/framework/upload_port；库依赖锁定版本；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看 Flash/内存大小 | idf.py size && idf.py size-components | ESP-IDF v5.5.x | 对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区 |
| Arduino CLI 烧录/串口 | arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200 | arduino-esp32 3.3.x | Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB |
| Arduino CLI 编译 | arduino-cli compile --fqbn esp32:esp32:esp32s3 . | arduino-esp32 3.3.x | 板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装 |
| esptool 写 Flash | esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin | esptool v4.x | 偏移地址与分区表一致；写前确认芯片/Flash 模式与频率 |
| 配置另存/对比 | idf.py save-defconfig && idf.py menuconfig | ESP-IDF v5.5.x | 保存 sdkconfig.defaults 便于复现；注意不要提交本机路径 |
| 创建工程 | idf.py create-project -n my_app | ESP-IDF v5.5.x | 生成最小 CMake 工程；从 examples 拷贝更实用 |

## 命令 / 代码片段

```bash
# ESP32-S2 常用命令片段（按本表顺序执行）
# 查看 Flash/内存大小 | ESP-IDF v5.5.x
idf.py size && idf.py size-components
# Arduino CLI 烧录/串口 | arduino-esp32 3.3.x
arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
# Arduino CLI 编译 | arduino-esp32 3.3.x
arduino-cli compile --fqbn esp32:esp32:esp32s3 .
# esptool 写 Flash | esptool v4.x
esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin
# 配置另存/对比 | ESP-IDF v5.5.x
idf.py save-defconfig && idf.py menuconfig
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-S2「查看 Flash/内存大小」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S2-Saola-1 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区。
- 边界条件：Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「查看 Flash/内存大小」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看 Flash/内存大小」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO
- ESP32-S2 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-esp32-s2-toolchain-005](./r01-esp32-s2-toolchain-005.md)

---

**上一篇**：[ESP32-S2 工具链命令速查表：esptool 识别芯片（ESP32-S2-WROOM](./r01-esp32-s2-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 模块接线速查表：继电器模块（1/2/4 路）（ESP32-S2-WROOM](./r01-esp32-s2-wiring-001.md)
