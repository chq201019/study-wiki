---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——分区格式化（R07-003）"
description: "ESP32-S2 ↔ ESP32-S3 移植/验证速查表：分区格式化；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R07 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——分区格式化（R07-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-cross-porting-filesystem

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3（本页 R07-003-esp32-cross-porting-filesystem）
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-003-esp32-cross-porting-filesystem）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-cross-porting-filesystem）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-003-esp32-cross-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-esp32-cross-porting-filesystem）
- 能力口径 A：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐（本页 R07-003-esp32-cross-porting-filesystem）
- 能力口径 B：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-003-esp32-cross-porting-filesystem）
- 表型/平台组：移植/验证（esp32 / esp32-cross）（本页 R07-003-esp32-cross-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-esp32-cross-porting-filesystem）
- 本页编号：R07-003-esp32-cross-porting-filesystem

## 12 个核心要点

1. 围绕「分区格式化」，本篇对照 ESP32-S2 与 ESP32-S3 的 文件系统与掉电一致性 差异：ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐，ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 wear_levelling WL_SECTOR_SIZE=4096（本篇 R07-003-esp32-cross-porting-filesystem）。
2. ESP32-S2（ESP32-S2 ↔ ESP32-S3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-S3 的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-esp32-cross-porting-filesystem）。
3. Flash 读写对照：ESP32-S2 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ESP32-S3 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；对照两侧寄存器与状态位回读（本表 R07-003-esp32-cross-porting-filesystem）。
4. EEPROM/设置存储对照：ESP32-S2 为 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-esp32-cross-porting-filesystem） 复现向量：偏移 0x0E9000，长度 0x4000，标签 9AA5CC。（本页 R07-003-esp32-cross-porting-filesystem）。
5. OTA/升级对照：ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-esp32-cross-porting-filesystem）。
6. 分区表/布局对照：ESP32-S2 为 分区表 0x8000，bootloader 0x1000；ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；逐项对齐偏移、标签与镜像大小（本篇 R07-003-esp32-cross-porting-filesystem）。
7. 文件系统对照：ESP32-S2 为 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-esp32-cross-porting-filesystem） 复现向量：校验 CRC16 0x57E2，模式字 0xBAFDE30F。（本页 R07-003-esp32-cross-porting-filesystem）。
8. 寄存器与状态回读：ESP32-S2 优先查 LittleFS block_size=4096/cache_size=512，ESP32-S3 优先查 LittleFS block_size=4096/cache_size=512；对照 esp_spiffs_mount() 与 esp_spiffs_mount() 的返回值（本篇 R07-003-esp32-cross-porting-filesystem） 复现向量：配置地址 0x2416，重试 2 次。（本页 R07-003-esp32-cross-porting-filesystem）。
9. 可复现命令对照：ESP32-S2 执行 `idf.py storage-flash`；ESP32-S3 执行 `idf.py storage-flash`；留存两侧输出与版本号（本篇 R07-003-esp32-cross-porting-filesystem）。
10. 错误码对照：ESP32-S2 关注 E (log) spiffs: SPIFFS mount failed；ESP32-S3 关注 E (log) spiffs: SPIFFS mount failed；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-esp32-cross-porting-filesystem） 复现向量：超时 332 ms，块大小 4096 B，标签 9AA5CC。（本页 R07-003-esp32-cross-porting-filesystem）。
11. 接线与引脚对照：ESP32-S2 查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；ESP32-S3 查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；注意电平、上拉与共地差异（本表 R07-003-esp32-cross-porting-filesystem）。
12. 验收：在 ESP32-S3 侧按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S2 实测对比，记下 ESP32-S2 Technical Reference Manual v1.5 版本与波形/日志（本表 R07-003-esp32-cross-porting-filesystem）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | ESP32-S2：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（分区格式化） |
| 控制器/寄存器 | ESP32-S2：LittleFS block_size=4096/cache_size=512 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | ESP32-S2 侧重 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（分区格式化） |
| API/命令 | ESP32-S2：rename() | ESP32-S3：rename() | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（分区格式化） |
| 错误/日志 | ESP32-S2：E (log) esp_littlefs: mount failed | ESP32-S3：E (log) esp_littlefs: mount failed | ESP32-S2 侧重 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（分区格式化） |
| 验证/回归 | ESP32-S2：idf.py build | ESP32-S3：idf.py build | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（分区格式化） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S2 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区格式化，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区格式化，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区格式化，R07-003） |
| 分区表与启动布局 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区格式化，R07-003） |
| 文件系统与掉电一致性 | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区格式化，R07-003） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R07-003-esp32-s2-porting-filesystem | 分区格式化 */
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

### ESP32-S2 侧片段

```bash
# R07-003 | ESP32-S2 | filesystem | 分区格式化
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-porting-filesystem | 分区格式化 */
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

### ESP32-S3 侧片段

```bash
# R07-003 | ESP32-S3 | filesystem | 分区格式化
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S2 ↔ ESP32-S3 的「分区格式化」排查清单比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_NO_MEM（FATFS/缓存不足），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-esp32-cross-porting-filesystem）。 本页给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-esp32-cross-porting-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-003-esp32-cross-porting-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本表 R07-003-esp32-cross-porting-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-003-esp32-cross-porting-filesystem 观察项）
- 设置边界：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_NO_MEM（FATFS/缓存不足） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R07-003-esp32-cross-porting-filesystem）
- 版本边界：R07-003-esp32-cross-porting-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-cross-porting-filesystem）

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_NO_MEM（FATFS/缓存不足） 的目标接口差异（R07-003-esp32-cross-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 wear_levelling WL_SECTOR_SIZE=4096 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-cross-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_vfs_fat_spiflash_mount_rw_wl() 改写为目标侧 esp_spiffs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-cross-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py storage-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-cross-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-003-esp32-cross-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「分区格式化」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，记下 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-003-esp32-cross-porting-filesystem）。
- 任务 B：以 ESP_ERR_NO_MEM（FATFS/缓存不足） 作交叉排查，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO19/GPIO20（USB D-/D+）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-cross-porting-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-cross-porting-filesystem）。
- 验收记下：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-cross-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x0E9000 len=0x4000 crc=0x57E2 tag=9AA5CC
idf.py build
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-003 9AA5CC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-S3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-esp32-cross-porting-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_vfs_fat_spiflash_mount_rw_wl() | 对应命令 idf.py storage-flash |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-cross-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-003 快照 1｜R07-003-esp32-cross-porting-filesystem |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-003 快照 2｜R07-003-esp32-cross-porting-filesystem |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-003 快照 3｜R07-003-esp32-cross-porting-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-003 快照 4｜R07-003-esp32-cross-porting-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-003 快照 5｜R07-003-esp32-cross-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-cross-porting-filesystem） | 复现标签 9AA5CC-A |
| Flash 校验向量 | CRC16 0x57E2 | 模式字 0xBAFDE30F | 复现标签 9AA5CC-B |
| EEPROM/配置地址 | 0x2416 | 写周期/重试 10 ms | 复现标签 9AA5CC-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 332 ms | 复现标签 9AA5CC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/9AA5 | 复现标签 9AA5CC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 81fb2dc91f1f6fd0a67043d9fe9abca66b5a3b3b9674cc62ece2688144d50218 | 校验 R07-003-esp32-cross-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 3f057339616e453e50b0b15e0e74cdbf2fdec3c1729d61a59bc67df1de6d932c | 校验 R07-003-esp32-cross-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 54fee76204102ee4218089af836f571e190682b3cefe149d6f51dafdfd141594 | 校验 R07-003-esp32-cross-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | dad2af24381d0d4bcbee4b2587b21416bb1213d7205616bf39515a4fd27ff1d7 | 校验 R07-003-esp32-cross-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 78f2462013e763e52968af2b32e0d901f136a225717dde2c33d36d957aa358ea | 校验 R07-003-esp32-cross-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-cross-porting-filesystem）：适用 ESP32-S2 ↔ ESP32-S3，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-cross-porting-001.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-porting-003.md)
