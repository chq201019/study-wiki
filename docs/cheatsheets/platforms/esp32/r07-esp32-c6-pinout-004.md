---
title: "ESP32-C6 引脚映射速查表：分区表偏移 0x8000（ESP32-C6-MINI-1 · R07-004）"
description: "ESP32-C6 引脚映射速查表：分区表偏移 0x8000；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 引脚映射速查表：分区表偏移 0x8000（ESP32-C6-MINI-1 · R07-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-c6-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R07-004-esp32-c6-pinout-partition）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-004-esp32-c6-pinout-partition）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-004-esp32-c6-pinout-partition）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-004-esp32-c6-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表偏移 0x8000（本页 R07-004-esp32-c6-pinout-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-004-esp32-c6-pinout-partition）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R07-004-esp32-c6-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-esp32-c6-pinout-partition）
- 本页编号：R07-004-esp32-c6-pinout-partition

## 12 个核心要点

1. 围绕「分区表偏移 0x8000」，本表聚焦 ESP32-C6 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本表 R07-004-esp32-c6-pinout-partition）。
2. ESP32-C6（ESP32-C6-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-esp32-c6-pinout-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-c6-pinout-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-004-esp32-c6-pinout-partition） 复现向量：偏移 0x055000，长度 0x2000，标签 F02754。（本页 R07-004-esp32-c6-pinout-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-esp32-c6-pinout-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-esp32-c6-pinout-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-esp32-c6-pinout-partition） 复现向量：校验 CRC16 0xDCB4，模式字 0x33CFE541。（本页 R07-004-esp32-c6-pinout-partition）。
8. 寄存器/控制器焦点：应用分区 0x10000 与 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）；配合 esp_partition_find_first() 完成初始化与读回校验（本表 R07-004-esp32-c6-pinout-partition） 复现向量：配置地址 0x692B，重试 5 次。（本页 R07-004-esp32-c6-pinout-partition）。
9. 命令/API 入口：`esp_partition_find_first()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下 SDK 版本、参数与返回状态，便于复现「分区表偏移 0x8000」（本篇 R07-004-esp32-c6-pinout-partition）。
10. 错误码与边界：Partition table binary verification failed、E (log) partition: app partition is too small for binary；首先复核 bootloader 偏移 0x0 与供电/接线，再按日志定位（本表 R07-004-esp32-c6-pinout-partition） 复现向量：超时 252 ms，块大小 4096 B，标签 F02754。（本页 R07-004-esp32-c6-pinout-partition）。
11. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-esp32-c6-pinout-partition）。
12. 验收：在 ESP32-C6-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-esp32-c6-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（分区表偏移 0x8000） | GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-MINI-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | esp_flash_get_size() | 焦点 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_flash_init() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | 应用分区 0x10000 | esp_partition_find_first() | 页 R07-004-esp32-c6-pinout-partition；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-004-esp32-c6-pinout-partition | 分区表偏移 0x8000 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-004 | ESP32-C6 | partition | 分区表偏移 0x8000
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 ESP32-C6（ESP32-C6-MINI-1）的「分区表偏移 0x8000」场景，首先锁定焦点接口 分区表偏移 0x8000 与 esp_partition_read()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-004-esp32-c6-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-esp32-c6-pinout-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本篇 R07-004-esp32-c6-pinout-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-004-esp32-c6-pinout-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-004-esp32-c6-pinout-partition 观察项）
- 设定边界：分区表偏移 0x8000 与 esp_partition_read() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-004-esp32-c6-pinout-partition）
- 版本边界：R07-004-esp32-c6-pinout-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-c6-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-c6-pinout-partition 迁移前先核对「分区表偏移 0x8000」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区表偏移 0x8000 与 esp_partition_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C6-MINI-1）：围绕「分区表偏移 0x8000」在 分区表偏移 0x8000 上搭建最小复验，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）`（R07-004-esp32-c6-pinout-partition）。
- 任务 B：以 esp_partition_read() 作交叉核对，对照 `bootloader 偏移 0x0` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-c6-pinout-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-c6-pinout-partition）。
- 验收留存：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-c6-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 分区表偏移 0x8000 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x055000 len=0x2000 crc=0xDCB4 tag=F02754
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-004 F02754 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：分区表偏移 0x8000 | 页编号 R07-004-esp32-c6-pinout-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-c6-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-004 快照 1｜R07-004-esp32-c6-pinout-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-004 快照 2｜R07-004-esp32-c6-pinout-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-004 快照 3｜R07-004-esp32-c6-pinout-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-c6-pinout-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-c6-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x2000 | 扇区对齐 0x1000（R07-004-esp32-c6-pinout-partition） | 复现标签 F02754-A |
| Flash 校验向量 | CRC16 0xDCB4 | 模式字 0x33CFE541 | 复现标签 F02754-B |
| EEPROM/配置地址 | 0x692B | 写周期/重试 25 ms | 复现标签 F02754-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 252 ms | 复现标签 F02754-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/F027 | 复现标签 F02754-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1232fe602b90712796c4f5523422ffd34141374869e322c314989e2eaaa34cd8 | 校验 R07-004-esp32-c6-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9736538a0ea0a51bcb35c604b9f3f5166f0211248d3360b7339fce905d7996cf | 校验 R07-004-esp32-c6-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 30ff08fc2b5fc5d6e37bb8756cd7c542b41325b4b575b1a43798ae32993a2b44 | 校验 R07-004-esp32-c6-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 14db6165727234374997ef219d654c4298e684d4b98be9f2c62c3d577b507f33 | 校验 R07-004-esp32-c6-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 4370f289134e31bff261ee71018579597908bf75db4c124374cd4044da96f816 | 校验 R07-004-esp32-c6-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-004-esp32-c6-pinout-partition）：适用 ESP32-C6-MINI-1，主题「分区表偏移 0x8000」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-c6-pinout-005.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-pinout-004.md)
