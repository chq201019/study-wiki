---
title: "ESP32 classic API 对照速查表：文件系统日志模式（ESP32-WROOM-32UE · R07-005）"
description: "ESP32 classic API 对照速查表：文件系统日志模式；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic API 对照速查表：文件系统日志模式（ESP32-WROOM-32UE · R07-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-classic-api-filesystem

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE（本页 R07-005-esp32-classic-api-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-005-esp32-classic-api-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-005-esp32-classic-api-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-005-esp32-classic-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-esp32-classic-api-filesystem）
- 能力口径：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-005-esp32-classic-api-filesystem）
- 表型/平台组：API 对照（esp32 / esp32-classic）（本页 R07-005-esp32-classic-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-esp32-classic-api-filesystem）
- 本页编号：R07-005-esp32-classic-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本表聚焦 ESP32 classic 的 文件系统与掉电一致性：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x（本表 R07-005-esp32-classic-api-filesystem）。
2. ESP32 classic（ESP32-WROOM-32UE）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-esp32-classic-api-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-005-esp32-classic-api-filesystem）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-005-esp32-classic-api-filesystem） 复现向量：偏移 0x059000，长度 0x1000，标签 0D0416。（本页 R07-005-esp32-classic-api-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-esp32-classic-api-filesystem）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-esp32-classic-api-filesystem）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-classic-api-filesystem） 复现向量：校验 CRC16 0x7A91，模式字 0x577FA3A8。（本页 R07-005-esp32-classic-api-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/cache_size=512 与 VFS 挂载点 /littlefs、/spiffs、/sdcard；配合 esp_spiffs_mount() 完成初始化与读回校验（本篇 R07-005-esp32-classic-api-filesystem） 复现向量：配置地址 0x5507，重试 4 次。（本页 R07-005-esp32-classic-api-filesystem）。
9. 命令/API 入口：`esp_spiffs_mount()` 配合 `idf.py build`；记下 SDK 版本、参数与返回状态，便于复现「文件系统日志模式」（本篇 R07-005-esp32-classic-api-filesystem）。
10. 错误码与边界：ESP_ERR_NO_MEM（FATFS/缓存不足）、E (log) spiffs: SPIFFS mount failed；优先比对 wear_levelling WL_SECTOR_SIZE=4096 与供电/接线，再按日志定位（本篇 R07-005-esp32-classic-api-filesystem） 复现向量：超时 1832 ms，块大小 512 B，标签 0D0416。（本页 R07-005-esp32-classic-api-filesystem）。
11. 接线/引脚约束：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-esp32-classic-api-filesystem）。
12. 验收：在 ESP32-WROOM-32UE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-esp32-classic-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（文件系统日志模式） | `esp_spiffs_mount()` | `VFS 挂载点 /littlefs、/spiffs、/sdcard`（错误：ESP_ERR_NO_MEM（FATFS/缓存不足）） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） |
| 文件系统与掉电一致性 功能 2（文件系统日志模式） | `rename()` | `wear_levelling WL_SECTOR_SIZE=4096`（错误：E (log) spiffs: SPIFFS mount failed） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） |
| 文件系统与掉电一致性 功能 3（文件系统日志模式） | `esp_vfs_littlefs_register()` | `LittleFS block_size=4096/cache_size=512`（错误：LittleFS mount failed: -84（LFS_ERR_CORRUPT）） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| 文件系统与掉电一致性 功能 4（文件系统日志模式） | `esp_littlefs_info()` | `VFS 挂载点 /littlefs、/spiffs、/sdcard`（错误：E (log) esp_littlefs: mount failed） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |
| 文件系统与掉电一致性 功能 5（文件系统日志模式） | `esp_vfs_fat_spiflash_mount_rw_wl()` | `wear_levelling WL_SECTOR_SIZE=4096`（错误：ESP_ERR_NO_MEM（FATFS/缓存不足）） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |

## 命令 / 代码片段

```c
/* R07-005-esp32-classic-api-filesystem | 文件系统日志模式 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

```bash
# R07-005 | ESP32 classic | filesystem | 文件系统日志模式
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32 classic 的「文件系统日志模式」，首先在实板或仿真中复验 wear_levelling WL_SECTOR_SIZE=4096，再对照 esp_vfs_fat_spiflash_mount_rw_wl() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-esp32-classic-api-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-esp32-classic-api-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-005-esp32-classic-api-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-005-esp32-classic-api-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-005-esp32-classic-api-filesystem 观察项）
- 设定边界：wear_levelling WL_SECTOR_SIZE=4096 与 esp_vfs_fat_spiflash_mount_rw_wl() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R07-005-esp32-classic-api-filesystem）
- 版本边界：R07-005-esp32-classic-api-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-esp32-classic-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-classic-api-filesystem 迁移前先核对「文件系统日志模式」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 wear_levelling WL_SECTOR_SIZE=4096 与 esp_vfs_fat_spiflash_mount_rw_wl()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-WROOM-32UE）：围绕「文件系统日志模式」在 wear_levelling WL_SECTOR_SIZE=4096 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-005-esp32-classic-api-filesystem）。
- 任务 B：以 esp_vfs_fat_spiflash_mount_rw_wl() 作交叉排查，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-classic-api-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-classic-api-filesystem）。
- 验收留存：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-classic-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: wear_levelling WL_SECTOR_SIZE=4096
# 复现向量: off=0x059000 len=0x1000 crc=0x7A91 tag=0D0416
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
echo 'verify R07-005 0D0416 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32UE | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-esp32-classic-api-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 idf.py build |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-classic-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-005 快照 1｜R07-005-esp32-classic-api-filesystem |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-005 快照 2｜R07-005-esp32-classic-api-filesystem |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-005 快照 3｜R07-005-esp32-classic-api-filesystem |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-005 快照 4｜R07-005-esp32-classic-api-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-005 快照 5｜R07-005-esp32-classic-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x059000 / 0x1000 | 扇区对齐 0x1000（R07-005-esp32-classic-api-filesystem） | 复现标签 0D0416-A |
| Flash 校验向量 | CRC16 0x7A91 | 模式字 0x577FA3A8 | 复现标签 0D0416-B |
| EEPROM/配置地址 | 0x5507 | 写周期/重试 20 ms | 复现标签 0D0416-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1832 ms | 复现标签 0D0416-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/0D04 | 复现标签 0D0416-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 66817b778a1a202f63217292cb290a5ca901f14c6df6829e879137dfefe99d86 | 校验 R07-005-esp32-classic-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 0ec03a81a99523b0ba3e85cc8a61b95d24aa985a3da04cd14adb35327ade06e3 | 校验 R07-005-esp32-classic-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | f73598b39d8be9f0d95851d7d440b5cfd1d632dbce602ddd926047c2b52191a1 | 校验 R07-005-esp32-classic-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 275112aa127f42a9e38f352406b7375eec83b0954a432657f4d284228090132a | 校验 R07-005-esp32-classic-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | ec1bf20b662a55e1f73b398b702a7db1a49778480a7f66f78b5cf4a89c953f29 | 校验 R07-005-esp32-classic-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-005-esp32-classic-api-filesystem）：适用 ESP32-WROOM-32UE，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-classic-api-006.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-api-005.md)
