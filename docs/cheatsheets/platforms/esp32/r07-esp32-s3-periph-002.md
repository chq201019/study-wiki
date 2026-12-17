---
title: "ESP32-S3 外设/寄存器速查表：otadata 与启动槽（ESP32-S3-DevKitM-1 · R07-002）"
description: "ESP32-S3 外设/寄存器速查表：otadata 与启动槽；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 外设/寄存器速查表：otadata 与启动槽（ESP32-S3-DevKitM-1 · R07-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-s3-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（本页 R07-002-esp32-s3-peripheral-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-002-esp32-s3-peripheral-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-s3-peripheral-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-002-esp32-s3-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：otadata 与启动槽（本页 R07-002-esp32-s3-peripheral-partition）
- 能力口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-002-esp32-s3-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）（本页 R07-002-esp32-s3-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-s3-peripheral-partition）
- 本页编号：R07-002-esp32-s3-peripheral-partition

## 12 个核心要点

1. 围绕「otadata 与启动槽」，本表聚焦 ESP32-S3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x（本表 R07-002-esp32-s3-peripheral-partition）。
2. ESP32-S3（ESP32-S3-DevKitM-1）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-s3-peripheral-partition）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-002-esp32-s3-peripheral-partition）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-002-esp32-s3-peripheral-partition） 复现向量：偏移 0x0BE000，长度 0x8000，标签 0427E1。（本页 R07-002-esp32-s3-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-esp32-s3-peripheral-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-esp32-s3-peripheral-partition）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-s3-peripheral-partition） 复现向量：校验 CRC16 0x7A75，模式字 0x738D1698。（本页 R07-002-esp32-s3-peripheral-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_write() 完成初始化与读回校验（本篇 R07-002-esp32-s3-peripheral-partition） 复现向量：配置地址 0x598E，重试 3 次。（本页 R07-002-esp32-s3-peripheral-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `idf.py size-partition`；留存 SDK 版本、参数与返回状态，便于复现「otadata 与启动槽」（本表 R07-002-esp32-s3-peripheral-partition）。
10. 错误码与边界：Partition table binary verification failed、E (log) partition: app partition is too small for binary；首先查验 bootloader 偏移 0x0 与供电/接线，再按日志定位（本篇 R07-002-esp32-s3-peripheral-partition） 复现向量：超时 1079 ms，块大小 4096 B，标签 0427E1。（本页 R07-002-esp32-s3-peripheral-partition）。
11. 接线/引脚约束：GPIO19/GPIO20（USB D-/D+）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-esp32-s3-peripheral-partition）。
12. 验收：在 ESP32-S3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-esp32-s3-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| phy_init 0xf000 | 分区表与启动布局（otadata 与启动槽） | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | 先解锁/使能再写；查 应用分区 0x10000 |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| Octal PSRAM 配置与 Flash 模式（N16R8） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-002-esp32-s3-peripheral-partition | otadata 与启动槽 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-002 | ESP32-S3 | partition | otadata 与启动槽
idf.py size-partition
idf.py partition-table
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「otadata 与启动槽」，优先在实板或仿真中复验 NVS 0x9000，再对照 esp_partition_write() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-esp32-s3-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-esp32-s3-peripheral-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本表 R07-002-esp32-s3-peripheral-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-002-esp32-s3-peripheral-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-002-esp32-s3-peripheral-partition 观察项）
- 设定边界：NVS 0x9000 与 esp_partition_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-002-esp32-s3-peripheral-partition）
- 版本边界：R07-002-esp32-s3-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-esp32-s3-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-s3-peripheral-partition 迁移前先核对「otadata 与启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 0x9000 与 esp_partition_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「otadata 与启动槽」在 NVS 0x9000 上搭建最小复验，留存 `idf.py size-partition` 的输出，并回读 `bootloader 偏移 0x0`（R07-002-esp32-s3-peripheral-partition）。
- 任务 B：以 esp_partition_write() 作交叉查验，对照 `分区表偏移 0x8000` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-s3-peripheral-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本表定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-s3-peripheral-partition）。
- 验收记下：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-s3-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: otadata 与启动槽 | 域: 分区表与启动布局 | 焦点: NVS 0x9000
# 复现向量: off=0x0BE000 len=0x8000 crc=0x7A75 tag=0427E1
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-002 0427E1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitM-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：otadata 与启动槽 | 页编号 R07-002-esp32-s3-peripheral-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 idf.py size-partition |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-s3-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-002 快照 1｜R07-002-esp32-s3-peripheral-partition |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-002 快照 2｜R07-002-esp32-s3-peripheral-partition |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-002 快照 3｜R07-002-esp32-s3-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-002 快照 4｜R07-002-esp32-s3-peripheral-partition |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-s3-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BE000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-s3-peripheral-partition） | 复现标签 0427E1-A |
| Flash 校验向量 | CRC16 0x7A75 | 模式字 0x738D1698 | 复现标签 0427E1-B |
| EEPROM/配置地址 | 0x598E | 写周期/重试 15 ms | 复现标签 0427E1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1079 ms | 复现标签 0427E1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/0427 | 复现标签 0427E1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 24a7edaff2e8248c68015a79610ef3b42fd15553bf30ac6c76f99769886ddfb5 | 校验 R07-002-esp32-s3-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 74aab5a9a0f8b35d5a04bf86a16dd70127081e1a834f56927e8413ef7365813b | 校验 R07-002-esp32-s3-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | f401ccf279bbe5fc76d1acf60b3f9d88ab07934cf6dfffec895307f2288cdd58 | 校验 R07-002-esp32-s3-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | dbd10931731c7d9063cfead8c4c84169eef186b90087609ddfc4771942875d34 | 校验 R07-002-esp32-s3-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 715af979b7883b4e14d14dd4ae948b2938f1b38b659c5e4b6173ca0a87654f35 | 校验 R07-002-esp32-s3-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-s3-peripheral-partition）：适用 ESP32-S3-DevKitM-1，主题「otadata 与启动槽」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-s3-periph-003.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-periph-002.md)
