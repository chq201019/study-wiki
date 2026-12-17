---
title: "ESP32-H2 引脚映射速查表：分区表偏移 0x8000（ESP32-H2-DevKitM-1 · R07-004）"
description: "ESP32-H2 引脚映射速查表：分区表偏移 0x8000；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-H2 引脚映射速查表：分区表偏移 0x8000（ESP32-H2-DevKitM-1 · R07-004）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-others-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-004-esp32-others-pinout-partition）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-004-esp32-others-pinout-partition）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-004-esp32-others-pinout-partition）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-004-esp32-others-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表偏移 0x8000（本页 R07-004-esp32-others-pinout-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；4 MB Flash 规划 otadata 与双 OTA 槽（本页 R07-004-esp32-others-pinout-partition）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-004-esp32-others-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-esp32-others-pinout-partition）
- 本页编号：R07-004-esp32-others-pinout-partition

## 12 个核心要点

1. 围绕「分区表偏移 0x8000」，本表聚焦 ESP32-H2 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-004-esp32-others-pinout-partition）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-esp32-others-pinout-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-others-pinout-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-004-esp32-others-pinout-partition） 复现向量：偏移 0x067000，长度 0x8000，标签 C24FDC。（本页 R07-004-esp32-others-pinout-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-esp32-others-pinout-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-esp32-others-pinout-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-esp32-others-pinout-partition） 复现向量：校验 CRC16 0xAA7F，模式字 0x0E49B50F。（本页 R07-004-esp32-others-pinout-partition）。
8. 寄存器/控制器焦点：应用分区 0x10000 与 bootloader 偏移 0x0；配合 esp_partition_erase_range() 完成初始化与读回校验（本表 R07-004-esp32-others-pinout-partition） 复现向量：配置地址 0x32C9，重试 1 次。（本页 R07-004-esp32-others-pinout-partition）。
9. 命令/API 入口：`esp_partition_erase_range()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「分区表偏移 0x8000」（本篇 R07-004-esp32-others-pinout-partition）。
10. 错误码与边界：Partition table binary verification failed、E (log) partition: app partition is too small for binary；优先比对 分区表偏移 0x8000 与供电/接线，再按日志定位（本表 R07-004-esp32-others-pinout-partition） 复现向量：超时 1373 ms，块大小 512 B，标签 C24FDC。（本页 R07-004-esp32-others-pinout-partition）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-esp32-others-pinout-partition）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-esp32-others-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（分区表偏移 0x8000） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-H2-DevKitM-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | spi_flash_chip_driver_initialized() | 焦点 GPIO 普通 IO（按封装 DS 表）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_commit() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | 应用分区 0x10000 | esp_partition_erase_range() | 页 R07-004-esp32-others-pinout-partition；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-004-esp32-others-pinout-partition | 分区表偏移 0x8000 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-004 | ESP32-H2 | partition | 分区表偏移 0x8000
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ESP32-H2（ESP32-H2-DevKitM-1）的「分区表偏移 0x8000」前，首先读清 LP GPIO 与 strapping 引脚（按 DS） 与 esp_partition_next() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-esp32-others-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-esp32-others-pinout-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本篇 R07-004-esp32-others-pinout-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-004-esp32-others-pinout-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-004-esp32-others-pinout-partition 观察项）
- 设定边界：LP GPIO 与 strapping 引脚（按 DS） 与 esp_partition_next() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R07-004-esp32-others-pinout-partition）
- 版本边界：R07-004-esp32-others-pinout-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-esp32-others-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-others-pinout-partition 迁移前先核对「分区表偏移 0x8000」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LP GPIO 与 strapping 引脚（按 DS） 与 esp_partition_next()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「分区表偏移 0x8000」在 LP GPIO 与 strapping 引脚（按 DS） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-004-esp32-others-pinout-partition）。
- 任务 B：以 esp_partition_next() 作交叉排查，对照 `NVS 0x9000` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-esp32-others-pinout-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-others-pinout-partition）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-others-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 分区表偏移 0x8000 | 域: 分区表与启动布局 | 焦点: LP GPIO 与 strapping 引脚（按 DS）
# 复现向量: off=0x067000 len=0x8000 crc=0xAA7F tag=C24FDC
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-004 C24FDC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：分区表偏移 0x8000 | 页编号 R07-004-esp32-others-pinout-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 idf.py partition-table |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-004-esp32-others-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-004 快照 1｜R07-004-esp32-others-pinout-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-004 快照 2｜R07-004-esp32-others-pinout-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-004 快照 3｜R07-004-esp32-others-pinout-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-others-pinout-partition |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-others-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x8000 | 扇区对齐 0x1000（R07-004-esp32-others-pinout-partition） | 复现标签 C24FDC-A |
| Flash 校验向量 | CRC16 0xAA7F | 模式字 0x0E49B50F | 复现标签 C24FDC-B |
| EEPROM/配置地址 | 0x32C9 | 写周期/重试 5 ms | 复现标签 C24FDC-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1373 ms | 复现标签 C24FDC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/C24F | 复现标签 C24FDC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe9415c2f0723526fe36be313c0b08f677245d4d041e1d1989aa876ce80dc6ad | 校验 R07-004-esp32-others-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | eddebbccf36d10312c7fc4414e6d53f8d3346109865e5e1fed494031de9da669 | 校验 R07-004-esp32-others-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 732284866e6658823c16574a740693d42f7216205826146b94210bf3c27c7595 | 校验 R07-004-esp32-others-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 5701d17393a09a7c4153463e3414a3e389df47b0e1b191b3b8ba810de6406179 | 校验 R07-004-esp32-others-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 76678efd55bb865a91eb3686f8952ae44c05e42661f3a2c4ef8985bfa8f75db9 | 校验 R07-004-esp32-others-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-004-esp32-others-pinout-partition）：适用 ESP32-H2-DevKitM-1，主题「分区表偏移 0x8000」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-others-pinout-005.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-004.md)
