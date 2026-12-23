---
title: "ESP32-C3 工具链命令速查表：创建工程（ESP32-C3-WROOM-02）"
description: "ESP32-C3 工具链命令速查表：创建工程；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ESP32-C3 工具链命令速查表：创建工程（ESP32-C3-WROOM-02）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **创建工程**：命令 `idf.py create-project -n my_app`；适用/版本：ESP-IDF v5.5.x；说明：生成最小 CMake 工程；从 examples 拷贝更实用。
2. **配置另存/对比** — 执行 `idf.py save-defconfig && idf.py menuconfig`（ESP-IDF v5.5.x）；操作要点：保存 sdkconfig.defaults 便于复现；注意不要提交本机路径；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`idf.py -p /dev/ttyUSB0 monitor`；版本边界：ESP-IDF v5.5.x；备注：波特率默认 115200；日志乱码查波特率/晶振/板卡选择；失败时先看首个 error/日志，不要反复盲目重试。
4. **eFuse 汇总**：命令 `esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac`；适用/版本：esptool v4.x / idf.py efuse-summary；说明：查看 eFuse 校准/安全配置；不要随意写 eFuse（不可逆）。
5. **全量构建** — 执行 `idf.py build`（ESP-IDF v5.5.x）；操作要点：首次构建慢；查看 Flash/RAM 占用；构建失败先看首个 error；执行前确认端口/目标/权限与环境变量。
6. **esptool 读 Flash**：`esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin`；版本边界：esptool v4.x；备注：救砖/备份分区；大容量读取慢，检查串口稳定；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB 调试**：命令 `xtensa-esp32-elf-gdb build/my_app.elf`；适用/版本：ESP-IDF v5.5.x；说明：S3/S2 用 xtensa-esp-elf-gdb；C3/C6 用 riscv32-esp-elf-gdb；连接 OpenOCD 端口 3333。
8. **Arduino CLI 烧录/串口** — 执行 `arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 . && arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200`（arduino-esp32 3.3.x）；操作要点：Arduino 与 IDF 分区/串口设置不同；端口可能是 ACM 或 USB；执行前确认端口/目标/权限与环境变量。
9. **esptool 识别芯片**：`esptool.py --chip auto -p /dev/ttyUSB0 chip_id`；版本边界：esptool v4.x；备注：确认芯片型号/串口连接；连接失败检查 BOOT/strapping 与驱动；失败时先看首个 error/日志，不要反复盲目重试。
10. **烧录并监控**：命令 `idf.py -p /dev/ttyUSB0 flash monitor`；适用/版本：ESP-IDF v5.5.x；说明：退出 monitor 用 Ctrl+]，烧录前确认串口权限/驱动；UART0 与 USB Serial/JTAG 端口不同。
11. **Arduino CLI 编译** — 执行 `arduino-cli compile --fqbn esp32:esp32:esp32s3 .`（arduino-esp32 3.3.x）；操作要点：板型 FQBN 按具体板卡（esp32s3/esp32c3/esp32c6）；先核心安装；执行前确认端口/目标/权限与环境变量。
12. **仅烧录 app**：`idf.py -p /dev/ttyUSB0 app-flash`；版本边界：ESP-IDF v5.5.x；备注：只更新应用不写 bootloader/分区表；适合调试迭代；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 创建工程 | idf.py create-project -n my_app | ESP-IDF v5.5.x | 生成最小 CMake 工程；从 examples 拷贝更实用 |
| 配置另存/对比 | idf.py save-defconfig && idf.py menuconfig | ESP-IDF v5.5.x | 保存 sdkconfig.defaults 便于复现；注意不要提交本机路径 |
| 串口监控 | idf.py -p /dev/ttyUSB0 monitor | ESP-IDF v5.5.x | 波特率默认 115200；日志乱码查波特率/晶振/板卡选择 |
| eFuse 汇总 | esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac | esptool v4.x / idf.py efuse-summary | 查看 eFuse 校准/安全配置；不要随意写 eFuse（不可逆） |
| 全量构建 | idf.py build | ESP-IDF v5.5.x | 首次构建慢；查看 Flash/RAM 占用；构建失败先看首个 error |
| esptool 读 Flash | esptool.py --chip auto -p /dev/ttyUSB0 read_flash 0x0 0x400000 backup.bin | esptool v4.x | 救砖/备份分区；大容量读取慢，检查串口稳定 |

## 命令 / 代码片段

```bash
# ESP32-C3 常用命令片段（按本表顺序执行）
# 创建工程 | ESP-IDF v5.5.x
idf.py create-project -n my_app
# 配置另存/对比 | ESP-IDF v5.5.x
idf.py save-defconfig && idf.py menuconfig
# 串口监控 | ESP-IDF v5.5.x
idf.py -p /dev/ttyUSB0 monitor
# eFuse 汇总 | esptool v4.x / idf.py efuse-summary
esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac
# 全量构建 | ESP-IDF v5.5.x
idf.py build
```

## 使用与核验建议

在 ESP32-C3-WROOM-02 上落实「创建工程」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：生成最小 CMake 工程；从 examples 拷贝更实用。
- 边界条件：保存 sdkconfig.defaults 便于复现；注意不要提交本机路径。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「创建工程」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「创建工程」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- ESP32-C3 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-esp32-c3-toolchain-002](./r01-esp32-c3-toolchain-002.md)

---

**上一篇**：[ESP32-C3 工具链命令速查表：OpenOCD JTAG 调试（ESP32-C3-MINI](./r01-esp32-c3-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-WROOM](./r01-esp32-c3-wiring-001.md)
