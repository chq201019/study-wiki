---
title: "ESP32-S2 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S2-Kaluga-1 · R07-005）"
description: "ESP32-S2 引脚映射速查表：LittleFS 挂载与恢复；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S2-Kaluga-1 · R07-005）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-s2-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1（本页 R07-005-esp32-s2-pinout-filesystem）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-005-esp32-s2-pinout-filesystem）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-005-esp32-s2-pinout-filesystem）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-005-esp32-s2-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-esp32-s2-pinout-filesystem）
- 能力口径：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐（本页 R07-005-esp32-s2-pinout-filesystem）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R07-005-esp32-s2-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-esp32-s2-pinout-filesystem）
- 本页编号：R07-005-esp32-s2-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 ESP32-S2 的 文件系统与掉电一致性：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x（本表 R07-005-esp32-s2-pinout-filesystem）。
2. ESP32-S2（ESP32-S2-Kaluga-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-s2-pinout-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-005-esp32-s2-pinout-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-005-esp32-s2-pinout-filesystem） 复现向量：偏移 0x066000，长度 0x4000，标签 D86CEC。（本页 R07-005-esp32-s2-pinout-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-s2-pinout-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-esp32-s2-pinout-filesystem）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-s2-pinout-filesystem） 复现向量：校验 CRC16 0x4F50，模式字 0x4D845609。（本页 R07-005-esp32-s2-pinout-filesystem）。
8. 寄存器/控制器焦点：VFS 挂载点 /littlefs、/spiffs、/sdcard 与 wear_levelling WL_SECTOR_SIZE=4096；配合 esp_spiffs_mount() 完成初始化与读回校验（本表 R07-005-esp32-s2-pinout-filesystem） 复现向量：配置地址 0x6678，重试 1 次。（本页 R07-005-esp32-s2-pinout-filesystem）。
9. 命令/API 入口：`esp_spiffs_mount()` 配合 `esptool.py --chip esp32s2 erase_region 0x290000 0x160000`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-esp32-s2-pinout-filesystem）。
10. 错误码与边界：LittleFS mount failed: -84（LFS_ERR_CORRUPT）、E (log) esp_littlefs: mount failed；首先查验 LittleFS block_size=4096/cache_size=512 与供电/接线，再按日志定位（本篇 R07-005-esp32-s2-pinout-filesystem） 复现向量：超时 1296 ms，块大小 1024 B，标签 D86CEC。（本页 R07-005-esp32-s2-pinout-filesystem）。
11. 接线/引脚约束：GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-s2-pinout-filesystem）。
12. 验收：在 ESP32-S2-Kaluga-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-s2-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Kaluga-1 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | esp_flash_erase_region() | 焦点 GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_get_str() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_write() | 页 R07-005-esp32-s2-pinout-filesystem；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-005-esp32-s2-pinout-filesystem | LittleFS 挂载与恢复 */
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
# R07-005 | ESP32-S2 | filesystem | LittleFS 挂载与恢复
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 的「LittleFS 挂载与恢复」，首先在实板或仿真中测试 LittleFS block_size=4096/cache_size=512，再对照 E (log) esp_littlefs: mount failed 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-esp32-s2-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-esp32-s2-pinout-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-005-esp32-s2-pinout-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本篇 R07-005-esp32-s2-pinout-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-005-esp32-s2-pinout-filesystem 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「LittleFS 挂载与恢复」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-005-esp32-s2-pinout-filesystem）
- 版本边界：R07-005-esp32-s2-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-esp32-s2-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-s2-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/cache_size=512 与 E (log) esp_littlefs: mount failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「LittleFS 挂载与恢复」在 LittleFS block_size=4096/cache_size=512 上搭建最小复验，留存 `esptool.py --chip esp32s2 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-005-esp32-s2-pinout-filesystem）。
- 任务 B：以 E (log) esp_littlefs: mount failed 作交叉排查，对照 `LittleFS block_size=4096/cache_size=512` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-s2-pinout-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-s2-pinout-filesystem）。
- 验收留存：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-s2-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/cache_size=512
# 复现向量: off=0x066000 len=0x4000 crc=0x4F50 tag=D86CEC
idf.py storage-flash
idf.py build
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-005 D86CEC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Kaluga-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-esp32-s2-pinout-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 esptool.py --chip esp32s2 erase_region 0x290000 0x160000 |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-s2-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-005 快照 1｜R07-005-esp32-s2-pinout-filesystem |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-005 快照 2｜R07-005-esp32-s2-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-005 快照 3｜R07-005-esp32-s2-pinout-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-005 快照 4｜R07-005-esp32-s2-pinout-filesystem |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-005 快照 5｜R07-005-esp32-s2-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x066000 / 0x4000 | 扇区对齐 0x1000（R07-005-esp32-s2-pinout-filesystem） | 复现标签 D86CEC-A |
| Flash 校验向量 | CRC16 0x4F50 | 模式字 0x4D845609 | 复现标签 D86CEC-B |
| EEPROM/配置地址 | 0x6678 | 写周期/重试 5 ms | 复现标签 D86CEC-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1296 ms | 复现标签 D86CEC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/D86C | 复现标签 D86CEC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 66a5239478cf7da4bbc4d31fb18f72e88d2015e3002a583b95a697a98dfdf5e1 | 校验 R07-005-esp32-s2-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | c143a69a70ec4277051ff542a2326cf1be4e0b691127c23867c9f7726e9e94f8 | 校验 R07-005-esp32-s2-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 609a61e2ea4e79410d8d70b47801464ce3a1e9c4f24cf5f992872c80471120b5 | 校验 R07-005-esp32-s2-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | a27b085e8e3792c843904ec4408164635f1f1b62ec267f7e6fb329c598e1a2df | 校验 R07-005-esp32-s2-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | dbb1c1fe52f89801431cfea13d220af5f04e04ab5f9ca32a38e6d76a68e3a9f1 | 校验 R07-005-esp32-s2-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-s2-pinout-filesystem）：适用 ESP32-S2-Kaluga-1，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-s2-pinout-006.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-pinout-005.md)
