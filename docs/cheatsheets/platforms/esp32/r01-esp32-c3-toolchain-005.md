---
title: "ESP32-C3 工具链命令速查表：配置另存/对比（ESP32-C3-WROOM-02）"
description: "ESP32-C3 工具链命令速查表：配置另存/对比；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C3 工具链命令速查表：配置另存/对比（ESP32-C3-WROOM-02）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：工具链命令（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **配置另存/对比**：命令 `idf.py save-defconfig && idf.py menuconfig`；适用/版本：ESP-IDF v5.5.x；说明：保存 sdkconfig.defaults 便于复现；注意不要提交本机路径。
2. **esptool 写 Flash** — 执行 `esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin`（esptool v4.x）；操作要点：偏移地址与分区表一致；写前确认芯片/Flash 模式与频率；执行前确认端口/目标/权限与环境变量。
3. **esptool 擦除**：`esptool.py --chip auto -p /dev/ttyUSB0 erase_flash`；版本边界：esptool v4.x；备注：清空整片 Flash；之后需重新烧录 bootloader/分区表/app；失败时先看首个 error/日志，不要反复盲目重试。
4. **eFuse 汇总**：命令 `esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac`；适用/版本：esptool v4.x / idf.py efuse-summary；说明：查看 eFuse 校准/安全配置；不要随意写 eFuse（不可逆）。
5. **增量/清理构建** — 执行 `idf.py build && idf.py fullclean`（ESP-IDF v5.5.x）；操作要点：target/配置改动后 fullclean 再 build；不要手删 build 内单个文件；执行前确认端口/目标/权限与环境变量。
6. **擦除整片 Flash**：`idf.py -p /dev/ttyUSB0 erase-flash`；版本边界：ESP-IDF v5.5.x；备注：清空 NVS/OTA/分区；量产/救砖前备份重要数据；失败时先看首个 error/日志，不要反复盲目重试。
7. **烧录分区表/引导**：命令 `idf.py -p /dev/ttyUSB0 partition-table-flash bootloader-flash`；适用/版本：ESP-IDF v5.5.x；说明：分区表/bootloader 变更后必须烧录；否则启动失败。
8. **仅烧录 app** — 执行 `idf.py -p /dev/ttyUSB0 app-flash`（ESP-IDF v5.5.x）；操作要点：只更新应用不写 bootloader/分区表；适合调试迭代；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD JTAG 调试**：`openocd -f board/esp32s3-builtin.cfg`；版本边界：OpenOCD 0.12+ / ESP-IDF；备注：JTAG 引脚按型号；ESP32-S3 内置 USB-JTAG 或外接 JTAG；启动/复位配置；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看 Flash/内存大小**：命令 `idf.py size && idf.py size-components`；适用/版本：ESP-IDF v5.5.x；说明：对比分区容量；RAM/Flash 超限先裁剪日志/协议栈/缓冲区。
11. **GDB 调试** — 执行 `xtensa-esp32-elf-gdb build/my_app.elf`（ESP-IDF v5.5.x）；操作要点：S3/S2 用 xtensa-esp-elf-gdb；C3/C6 用 riscv32-esp-elf-gdb；连接 OpenOCD 端口 3333；执行前确认端口/目标/权限与环境变量。
12. **esptool 读 MAC**：`esptool.py --chip auto -p /dev/ttyUSB0 read_mac`；版本边界：esptool v4.x；备注：核对 eFuse MAC；注意不要覆盖出厂校准区；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 配置另存/对比 | idf.py save-defconfig && idf.py menuconfig | ESP-IDF v5.5.x | 保存 sdkconfig.defaults 便于复现；注意不要提交本机路径 |
| esptool 写 Flash | esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin | esptool v4.x | 偏移地址与分区表一致；写前确认芯片/Flash 模式与频率 |
| esptool 擦除 | esptool.py --chip auto -p /dev/ttyUSB0 erase_flash | esptool v4.x | 清空整片 Flash；之后需重新烧录 bootloader/分区表/app |
| eFuse 汇总 | esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac | esptool v4.x / idf.py efuse-summary | 查看 eFuse 校准/安全配置；不要随意写 eFuse（不可逆） |
| 增量/清理构建 | idf.py build && idf.py fullclean | ESP-IDF v5.5.x | target/配置改动后 fullclean 再 build；不要手删 build 内单个文件 |
| 擦除整片 Flash | idf.py -p /dev/ttyUSB0 erase-flash | ESP-IDF v5.5.x | 清空 NVS/OTA/分区；量产/救砖前备份重要数据 |

## 命令 / 代码片段

```bash
# ESP32-C3 常用命令片段（按本表顺序执行）
# 配置另存/对比 | ESP-IDF v5.5.x
idf.py save-defconfig && idf.py menuconfig
# esptool 写 Flash | esptool v4.x
esptool.py --chip auto write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin
# esptool 擦除 | esptool v4.x
esptool.py --chip auto -p /dev/ttyUSB0 erase_flash
# eFuse 汇总 | esptool v4.x / idf.py efuse-summary
esptool.py --chip auto dump_mac && esptool.py --chip auto read_mac
# 增量/清理构建 | ESP-IDF v5.5.x
idf.py build && idf.py fullclean
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-C3「配置另存/对比」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-C3-WROOM-02 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：保存 sdkconfig.defaults 便于复现；注意不要提交本机路径。
- 边界条件：偏移地址与分区表一致；写前确认芯片/Flash 模式与频率。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「配置另存/对比」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「配置另存/对比」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ESP32-C3 工具链命令速查表：工程配置（ESP32-C3-MINI-1](./r01-esp32-c3-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 工具链命令速查表：烧录分区表/引导（ESP32-C3-DevKitM-1](./r01-esp32-c3-toolchain-006.md)
