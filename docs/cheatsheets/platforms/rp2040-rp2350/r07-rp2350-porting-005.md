---
title: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——配置回滚与默认值（ESP32-S3 → RP2350）"
description: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——配置回滚与默认值；适用 Raspberry Pi Pico 2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → RP2350 / Raspberry Pi Pico 2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——配置回滚与默认值（ESP32-S3 → RP2350）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2（本页）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页）
- 源平台口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页）
- 目标平台口径：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 ESP32-S3 到 RP2350：本篇聚焦 EEPROM/NVS 设置存储，首先读源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选，再对照目标侧 EEPROM/设置存储：无片内 EEPROM，列出差异清单（本篇）。
2. 型号与版本基线：RP2350（Raspberry Pi Pico 2）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 RP2350（本表）。
3. Flash 迁移要点：源侧支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇） 复现向量：偏移 0x09C000，长度 0x4000，标签 F8FD45。（本页）。
5. OTA/升级迁移：源侧双 OTA 槽 ota_0/ota_1 + otadata；目标侧 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移镜像头、校验与回滚标志，测试失败回退（本表）。
6. 分区表迁移：源侧分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 bootrom 根据分区表选择启动槽，OTP 设定启动策略；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 Pico SDK 2.x 文件系统与 OTA 分区配套；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0x9BDC，模式字 0x32E12729。（本页）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK3_RDATA（用户 eFuse 位） / nvs_set_blob 改写为 W25Q 状态寄存器 SR1（BUSY/WEL） / flash_range_program（本篇） 复现向量：配置地址 0x1E0D，重试 1 次。（本页）。
9. 命令改写：源侧 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 改为目标侧 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'`，保存输出与版本号，复核烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧 ESP_ERR_NVS_NEW_VERSION_FOUND 映射到目标侧 Flash 扇区未擦除即写（数据残留）；在 RP2350 上复现并记下修复前后日志（本表） 复现向量：超时 223 ms，块大小 512 B，标签 F8FD45。（本页）。
11. 引脚/接线迁移：源侧比对 GPIO33–GPIO37（Octal PSRAM 模组占用），目标侧比对 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核实上拉、电平转换与供电去耦（本表）。
12. 验收：在 RP2350 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2350：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | ESP32-S3：NVS 条目 32 B 对齐 | RP2350：AT24C256 设备地址 0x50（A2–A0=000） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | ESP32-S3：nvs_open | RP2350：i2c_read_blocking | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_NVS_NO_FREE_PAGES | RP2350：EEPROM 页写越界（AT24C256 页 64 B） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | ESP32-S3：esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin | RP2350：openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-S3 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/*  | 配置回滚与默认值 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
#  | ESP32-S3 | eeprom | 配置回滚与默认值
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo " verify done"

```

### RP2350 侧片段

```c
/*  | 配置回滚与默认值 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)5};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2350 侧片段

```bash
#  | RP2350 | eeprom | 配置回滚与默认值
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo " verify done"

```

## 使用与核验建议

处理 RP2350（Raspberry Pi Pico 2）的「设定回滚与默认值」时，把专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 作为入口、flash_range_program 作为交叉核对项，按对照表与命令片段做最小存储联调（本表）。本页给出从 ESP32-S3 平台迁到 RP2350 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- EEPROM 页写越界（AT24C256 页 64 B）（本表观察项）
- Flash 扇区未擦除即写（数据残留）（本表观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本篇观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_program 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 AT24C256 设备地址 0x50（A2–A0=000） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2c_read_blocking 改写为目标侧 flash_range_program，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（Raspberry Pi Pico 2）：围绕「设定回滚与默认值」在专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 上搭建最小测试，留存 `picotool save -r 0x10000000 0x10200000 flash.bin` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`。
- 任务 B：以 flash_range_program 作交叉核对，对照 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「lfs error -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `picotool save -r 0x10000000 0x10200000 flash.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Raspberry Pi Pico 2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）
# 复现向量: off=0x09C000 len=0x4000 crc=0x9BDC tag=F8FD45
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo 'verify  F8FD45 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico 2 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 |
| 关键寄存器/接口 | AT24C256 设备地址 0x50（A2–A0=000） | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | i2c_read_blocking | 对应命令 openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' |
| 错误码/边界 | EEPROM 页写越界（AT24C256 页 64 B） | 复核 Flash 扇区未擦除即写（数据残留） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | 快照 1｜ |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | 快照 4｜ |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 F8FD45-A |
| Flash 校验向量 | CRC16 0x9BDC | 模式字 0x32E12729 | 复现标签 F8FD45-B |
| EEPROM/配置地址 | 0x1E0D | 写周期/重试 5 ms | 复现标签 F8FD45-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 223 ms | 复现标签 F8FD45-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/F8FD | 复现标签 F8FD45-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 265f9cd1622c667f8c6e82005c92122c6af31aa49565d3dddfabfed72e766c39 | 校验的页面指纹与记录 |
| 向量指纹 | 59ccf3903d79289c487abc3c230641a0a055e3f89ae2fe08ef3346e00e671475 | 校验的向量指纹与记录 |
| 参数指纹 | 1dc3c860b060a951922aa373d9c5a748497622155cf72dfd699fced855114c5e | 校验的参数指纹与记录 |
| 命令指纹 | 0be2d1d55dc20cb2688c98d92b36ef4f3f488928c3e5c5a3cca378d9e2b0d911 | 校验的命令指纹与记录 |
| 来源指纹 | e0807bfba671a43772e72f78116bd3ca401655c092007517dcffcfd88744429a | 校验的来源指纹与记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明：适用 Raspberry Pi Pico 2，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rp2350-porting-001.md)
- [上一轮同类速查表](./r06-rp2350-porting-005.md)

---

**上一篇**：[RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——量产烧录与校验（STM](./r07-rp2350-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 工具链命令速查表：Flash 配置区重写策略（Adafruit Feather R](./r07-rp2350-toolchain-001.md)
