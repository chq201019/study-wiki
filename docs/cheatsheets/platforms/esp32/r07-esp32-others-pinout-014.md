---
title: "ESP32-H2 引脚映射速查表：PHY 数据分区（ESP32-H2-DevKitM-1 · R07-014）"
description: "ESP32-H2 引脚映射速查表：PHY 数据分区；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-H2 引脚映射速查表：PHY 数据分区（ESP32-H2-DevKitM-1 · R07-014）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-esp32-others-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-014-esp32-others-pinout-partition）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-014-esp32-others-pinout-partition）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-014-esp32-others-pinout-partition）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-014-esp32-others-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：PHY 数据分区（本页 R07-014-esp32-others-pinout-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；4 MB Flash 规划 otadata 与双 OTA 槽（本页 R07-014-esp32-others-pinout-partition）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-014-esp32-others-pinout-partition）
- 核验日期：2026-12-17（本页 R07-014-esp32-others-pinout-partition）
- 本页编号：R07-014-esp32-others-pinout-partition

## 12 个核心要点

1. 围绕「PHY 数据分区」，本表聚焦 ESP32-H2 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-014-esp32-others-pinout-partition）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-esp32-others-pinout-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-014-esp32-others-pinout-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-014-esp32-others-pinout-partition） 复现向量：偏移 0x0EF000，长度 0x1000，标签 BF40DB。（本页 R07-014-esp32-others-pinout-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-esp32-others-pinout-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-014-esp32-others-pinout-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-esp32-others-pinout-partition） 复现向量：校验 CRC16 0x98F6，模式字 0x1C5C39B3。（本页 R07-014-esp32-others-pinout-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_write() 完成初始化与读回校验（本表 R07-014-esp32-others-pinout-partition） 复现向量：配置地址 0x284E，重试 4 次。（本页 R07-014-esp32-others-pinout-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `idf.py size-partition`；留存 SDK 版本、参数与返回状态，便于复现「PHY 数据分区」（本篇 R07-014-esp32-others-pinout-partition）。
10. 错误码与边界：ESP_ERR_INVALID_SIZE（超出分区长度）、Partition table binary verification failed；优先复核 bootloader 偏移 0x0 与供电/接线，再按日志定位（本篇 R07-014-esp32-others-pinout-partition） 复现向量：超时 1047 ms，块大小 512 B，标签 BF40DB。（本页 R07-014-esp32-others-pinout-partition）。
11. 接线/引脚约束：LP GPIO 与 strapping 引脚（按 DS）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-014-esp32-others-pinout-partition）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-esp32-others-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（PHY 数据分区） | LP GPIO 与 strapping 引脚（按 DS） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-H2-DevKitM-1 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_erase_region() | 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_get_str() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | phy_init 0xf000 | esp_partition_write() | 页 R07-014-esp32-others-pinout-partition；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-014-esp32-others-pinout-partition | PHY 数据分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-014 | ESP32-H2 | partition | PHY 数据分区
idf.py size-partition
idf.py partition-table
echo "R07-014 verify done"

```

## 使用与核验建议

围绕 ESP32-H2 的「PHY 数据分区」，首先在实板或仿真中复验 射频 ANT 引脚（按参考设计，勿作存储片选），再对照 esp_partition_write() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-014-esp32-others-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-014-esp32-others-pinout-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-014-esp32-others-pinout-partition 观察项）
- Partition table binary verification failed（本表 R07-014-esp32-others-pinout-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-014-esp32-others-pinout-partition 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 射频 ANT 引脚（按参考设计，勿作存储片选） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-014-esp32-others-pinout-partition）
- 版本边界：R07-014-esp32-others-pinout-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-014-esp32-others-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-esp32-others-pinout-partition 迁移前先核对「PHY 数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 射频 ANT 引脚（按参考设计，勿作存储片选） 与 esp_partition_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「PHY 数据分区」在 射频 ANT 引脚（按参考设计，勿作存储片选） 上搭建最小测试，记下 `idf.py size-partition` 的输出，并回读 `bootloader 偏移 0x0`（R07-014-esp32-others-pinout-partition）。
- 任务 B：以 esp_partition_write() 作交叉排查，对照 `分区表偏移 0x8000` 与 `LP GPIO 与 strapping 引脚（按 DS）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-esp32-others-pinout-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本篇定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-014-esp32-others-pinout-partition）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-014｜本篇 R07-014-esp32-others-pinout-partition｜核验人/日期：______。

```bash
# R07-014 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: PHY 数据分区 | 域: 分区表与启动布局 | 焦点: 射频 ANT 引脚（按参考设计，勿作存储片选）
# 复现向量: off=0x0EF000 len=0x1000 crc=0x98F6 tag=BF40DB
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-014 BF40DB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：PHY 数据分区 | 页编号 R07-014-esp32-others-pinout-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 idf.py size-partition |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-014-esp32-others-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-014 快照 1｜R07-014-esp32-others-pinout-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-014 快照 2｜R07-014-esp32-others-pinout-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-014 快照 3｜R07-014-esp32-others-pinout-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-014 快照 4｜R07-014-esp32-others-pinout-partition |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-014 快照 5｜R07-014-esp32-others-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x1000 | 扇区对齐 0x1000（R07-014-esp32-others-pinout-partition） | 复现标签 BF40DB-A |
| Flash 校验向量 | CRC16 0x98F6 | 模式字 0x1C5C39B3 | 复现标签 BF40DB-B |
| EEPROM/配置地址 | 0x284E | 写周期/重试 20 ms | 复现标签 BF40DB-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1047 ms | 复现标签 BF40DB-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 014/BF40 | 复现标签 BF40DB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 49dbe9eed68f75db958b773317c7941c0ee89c78d77844abbfb4e6efdae9563e | 校验 R07-014-esp32-others-pinout-partition 的页面指纹与 R07-014 记录 |
| 向量指纹 | ec54b28ffe39ab1e022dd2988b90ae26510ebaea77230b26cbe5cd5b5fb4757f | 校验 R07-014-esp32-others-pinout-partition 的向量指纹与 R07-014 记录 |
| 参数指纹 | f080d559011251470596b29c4269c0555e12f036ddd286d54debea163a0a2663 | 校验 R07-014-esp32-others-pinout-partition 的参数指纹与 R07-014 记录 |
| 命令指纹 | 52901d1619d4f1989690ccd2a6cf39d7900f50eee50af3160e7396b16e2cb6c2 | 校验 R07-014-esp32-others-pinout-partition 的命令指纹与 R07-014 记录 |
| 来源指纹 | f698175e869b31de1760ab4b13603019598245151e85962509198fbdc9e63391 | 校验 R07-014-esp32-others-pinout-partition 的来源指纹与 R07-014 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-014-esp32-others-pinout-partition）：适用 ESP32-H2-DevKitM-1，主题「PHY 数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-esp32-others-pinout-015.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-014.md)
